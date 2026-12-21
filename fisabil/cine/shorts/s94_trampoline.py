# -*- coding: utf-8 -*-
"""Physics of Danger daily short J94: two on the trampoline. Most trampoline injuries happen when more than one
person jumps. The heavier jumper pushes the mat down and the mat stores elastic energy; when it springs back it
throws the lighter jumper up with more energy than they put in, and the small one cannot control the fall.
One jumper at a time, a net all round with the frame padded, and no somersaults (AAP policy statement).
    python fisabil/cine/shorts/s94_trampoline.py sheet - OUT.png [a b] | render VO_DIR OUT.mp4
"""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from apr_kit import *                                      # noqa: F401,F403
from s39_balcony import kid, KS

SCRIPT = os.path.join(HERE, "films", "shorts", "S94_trampoline.md")
PRE = "FS-P094"; SECTION = {3, 6, 10}
MY = 1400; GY = 1620; X0, X1 = 170, 910; BS = 1.5          # mat, ground, frame ends, the big jumper


def tramp(c, sag=0.0, sx=CX, a=1.0, net=0.0, pads=0.0, glow_=0.0):
    floor(c, GY, a)
    for x in (X0 + 30, X1 - 30):
        stroke(c, line((x, MY), (x - 40, GY)), WHITE, 9, a, glow=0.3); stroke(c, line((x, MY), (x + 40, GY)), WHITE, 9, a, glow=0.3)
    m = skia.Path(); m.moveTo(X0, MY); m.quadTo(sx, MY + 2 * sag, X1, MY)
    stroke(c, m, CYAN if glow_ <= 0 else lerp_col(CYAN, ORANGE, glow_), 10, a, glow=0.8 + glow_)
    for x in (X0, X1):
        p = skia.Path(); p.addRect(skia.Rect.MakeLTRB(x - 22, MY - 10, x + 22, MY + 14)); fill(c, p, BLUE_PAD if pads > 0 else WHITE, a)
    if pads > 0:
        for x in (X0, X1):
            p = skia.Path(); p.addRoundRect(skia.Rect.MakeLTRB(x - 50, MY - 26, x + 50, MY + 20), 16, 16); fill(c, p, (40, 110, 220), pads * a)
    if net > 0:
        for x in (X0, X1): stroke(c, line((x, MY), (x, MY - 720)), WHITE, 7, net * a, glow=0.3)
        for j in range(12):
            x = lerp(X0, X1, j / 11)
            stroke(c, line((x, MY - 720), (x, MY - 690)), WHITE, 3, 0.0)
        for j in range(15):
            y = MY - 48 * j
            stroke(c, line((X0, y), (X0, y - 48)), GREEN, 3, 0.6 * net * a, glow=0.4)
            stroke(c, line((X1, y), (X1, y - 48)), GREEN, 3, 0.6 * net * a, glow=0.4)
            for x in (X0, X1):
                stroke(c, line((x - 24, y), (x + 24, y)), GREEN, 3, 0.6 * net * a, glow=0.4)
        stroke(c, line((X0, MY - 720), (X1, MY - 720)), WHITE, 5, net * a, glow=0.3)


BLUE_PAD = (40, 110, 220)


def lerp_col(p, q, k): return tuple(int(lerp(p[j], q[j], k)) for j in range(3))


def big_j(c, x, y, t, **kw):
    """The big jumper with his feet at height y."""
    man(c, x, t, y=y, s=BS, **kw)


def little(c, x, y, t, rot=0.0, **kw):
    hip_ = (x, y - 57 * KS)
    if rot:
        c.save(); c.translate(x, y - 120); c.rotate(rot); c.translate(-x, -(y - 120))
    kid(c, hip_, KS, t, **kw)
    if rot: c.restore()


def bounce(t, per=1.1, h=260):
    ph = (t / per) % 1.0
    return h * 4 * ph * (1 - ph), ph


def shot(c, i, u, d, t):
    C = lambda s, *a, **k: caption(c, u, d, s, *a, **k)
    c.save()
    if i == 0:                                   # two jumping on the trampoline, a big one and a small one
        cam(c, 1.0, CX, 1150, t=t); dark(c)
        hb, ph = bounce(t, 1.1, 200); hs, _ = bounce(t + 0.55, 1.1, 150)
        sag = 70 * max(0, 1 - hb / 40)
        tramp(c, sag, 400)
        big_j(c, 400, MY + min(sag, 2 * sag) - hb, t, facing=1, gaze=0.5)
        little(c, 700, MY - hs, t, gaze=-0.4, hands=((680, MY - hs - 200), (720, MY - hs - 200)))
    elif i == 1:                                 # the small one flew higher than the big one... and landed wrong
        k = seg(u, 0.0, d)
        cam(c, 0.9, CX, 1050, t=t); dark(c)
        sag = 110 * (1 - seg(k, 0.0, 0.15))
        tramp(c, sag, 420)
        big_j(c, 420, MY + 2 * sag * 0.9 if k < 0.15 else MY - 120 * math.sin(math.pi * seg(k, 0.15, 0.6)), t, facing=1, gaze=0.6)
        ky = MY - 720 * math.sin(math.pi * seg(k, 0.05, 0.85))
        kx = lerp(700, 900, seg(k, 0.05, 0.85))
        little(c, kx, ky, t, rot=200 * smooth(seg(k, 0.3, 0.85)), fear=1.0)
        if k > 0.85: glow_blob(c, 900, MY - 40, 160, RED, 0.6 * seg(k, 0.85, 0.95)); c.drawPaint(skia.Paint(Color=col(RED, 0.2 * seg(k, 0.85, 0.9))))
    elif i == 2:                                 # most trampoline injuries happen when more than one person jumps
        cam(c, 1.0, CX, 1150, t=t); dark(c); tramp(c, 40, 400)
        big_j(c, 400, MY + 60, t, facing=1); little(c, 700, MY - 30, t)
        k = smooth(seg(u, 0.1 * d, 0.7 * d))
        ring(c, 550, 1190, 330, 0.75 * k, "", RED, 1.0)
    elif i == 3:                                 # the big one presses the mat down, and the mat stores energy
        k = smooth(seg(u, 0.1 * d, 0.6 * d))
        cam(c, 1.0, CX, 1150, t=t); dark(c)
        sag = 150 * k
        tramp(c, sag, 420, glow_=k)
        big_j(c, 420, MY + 1.5 * sag, t, facing=1, bend=(1, 1), knee=(-1, -1))
        little(c, 720, MY + 0.6 * sag, t, gaze=-0.5)
        for j in range(5):
            x = lerp(X0 + 60, X1 - 60, j / 4)
            arrow(c, x, MY + 2 * sag * 4 * ((x - X0) / (X1 - X0)) * (1 - (x - X0) / (X1 - X0)) * 0.5 + 60, x, MY + 2 * sag * 4 * ((x - X0) / (X1 - X0)) * (1 - (x - X0) / (X1 - X0)) * 0.5 + 20, ORANGE, 6, 0.0)
        glow_blob(c, 540, MY + sag, 300, ORANGE, 0.45 * k)
        label(c, "طاقة", 540, MY + 2 * sag + 150, 80, ORANGE, seg(u, 0.4 * d, 0.6 * d))
    elif i == 4:                                 # when it springs back, it throws the small one up with the energy of both
        k = seg(u, 0.0, d)
        cam(c, 0.9, CX, 1050, t=t); dark(c)
        sag = 150 * (1 - smooth(seg(k, 0.0, 0.2)))
        tramp(c, sag, 420, glow_=1 - seg(k, 0.0, 0.3))
        big_j(c, 420, MY + 1.5 * sag - 60 * math.sin(math.pi * seg(k, 0.2, 0.6)), t, facing=1)
        ky = MY + 0.6 * sag - 640 * eout(seg(k, 0.15, 0.7))
        little(c, 720, ky, t, fear=seg(k, 0.4, 0.7))
        arrow(c, 860, MY - 100, 860, MY - 100 - 520 * eout(seg(k, 0.15, 0.7)), ORANGE, 14, seg(k, 0.15, 0.3), head=40)
        label(c, "طاقة الاتنين", 260, MY - 640, 72, ORANGE, seg(u, 0.35 * d, 0.55 * d))
    elif i == 5:                                 # and the small one can't control that fall
        cam(c, 0.95, CX, 1100, t=t); dark(c); tramp(c, 0, 420)
        k = seg(u, 0.0, d)
        ky = MY - 600 + 330 * ein(k)
        little(c, lerp(640, 820, k), ky, t, rot=lerp(-30, 160, k), fear=1.0)
        glow_blob(c, lerp(640, 820, k), ky - 120, 170, RED, 0.3)
    elif i == 6:                                 # one: only one on the trampoline
        cam(c, 1.0, CX, 1150, t=t); dark(c)
        hs, ph = bounce(t, 1.0, 160); sag = 60 * max(0, 1 - hs / 30)
        tramp(c, sag, CX)
        little(c, CX, MY + sag - hs, t, gaze=0.2, hands=((CX - 60, MY - hs - 180), (CX + 60, MY - hs - 180)))
        check(c, 860, 900, 45, seg(u, 0.6 * d, 0.8 * d))
    elif i == 7:                                 # two: a net all round, and the metal covered
        k = smooth(seg(u, 0.05 * d, 0.5 * d)); p = smooth(seg(u, 0.4 * d, 0.75 * d))
        cam(c, 1.0, CX, 1150, t=t); dark(c)
        hs, _ = bounce(t, 1.0, 140); sag = 60 * max(0, 1 - hs / 30)
        tramp(c, sag, CX, net=k, pads=p)
        little(c, CX, MY + sag - hs, t, gaze=0.2)
        label(c, "الشبكة", X0 + 120, MY - 760, 62, GREEN, k)
        check(c, 860, 860, 45, seg(u, 0.75 * d, 0.92 * d))
    elif i == 8:                                 # three: no somersaults, that jump is the one that breaks the neck
        k = seg(u, 0.0, 0.8 * d)
        cam(c, 1.0, CX, 1150, t=t); dark(c); tramp(c, 0, CX)
        ky = MY - 520 * math.sin(math.pi * k)
        little(c, CX, ky, t, rot=360 * smooth(k))
        arc = skia.Path(); arc.addArc(skia.Rect.MakeLTRB(CX - 260, MY - 860, CX + 260, MY - 340), -150, 300)
        stroke(c, arc, YEL, 5, 0.5, glow=0.6, dash=(16, 12))
        xmark(c, 860, 880, 55, seg(u, 0.5 * d, 0.7 * d), 1.0, w=12)
    elif i == 9:                                 # one extra jump... could be the last
        cam(c, lerp(1.0, 1.35, smooth(seg(u, 0.0, d))), CX, 1000, t=t); dark(c); tramp(c, 0, 420)
        little(c, 720, MY - 620, t, rot=120, fear=1.0)
        glow_blob(c, 720, MY - 700, 220, RED, 0.35 * seg(u, 0.3 * d, 0.6 * d))
    else:
        outro(c, u, d, i, t, teaser="بكره: خطر جديد")
    c.restore()

    if i == 0: C("اتنين بينطوا… واحد كبير وواحد صغير", -1.0, px=74)
    elif i == 1: C("الصغير طار أعلى… ووقع غلط", 0.0, color=RED, px=88)
    elif i == 2: C("أغلب إصابات الترامبولين", 0.0, color=RED, px=90)
    elif i == 3: C("النسيج بيخزن طاقة", 0.0, color=ORANGE, px=100)
    elif i == 4: C("بيرمي الصغير لفوق", 0.0, color=ORANGE, px=100)
    elif i == 5: C("ما يقدرش يتحكم في الوقعة", 0.0, color=RED, px=88)
    elif i == 6: step(c, u, 1); C("واحد بس على الترامبولين", 0.3, color=GREEN, px=86)
    elif i == 7: step(c, u, 2); C("الشبكة حواليه… والحديد متغطي", 0.3, color=GREEN, px=78)
    elif i == 8: step(c, u, 3); C("من غير شقلبة", 0.3, color=GREEN, px=104)
    elif i == 9: C("نطة واحدة زيادة… ممكن تبقى الأخيرة", 0.0, color=RED, px=74)


def cfg():
    return cfg_default("urgent", sfx=[(when(1, 0.85), "drop", 0.10)])


if __name__ == "__main__":
    run(sys.argv, shot, SCRIPT, PRE, SECTION, tag="s94", cfg=cfg)
