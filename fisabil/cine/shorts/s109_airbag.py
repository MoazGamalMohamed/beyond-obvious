# -*- coding: utf-8 -*-
"""Physics of Danger daily short J109: a front airbag and a small child. The airbag fills with gas in a few
hundredths of a second (faster than a blink) and comes out at more than 200 km/h. An adult meets it with the chest
and is protected; a small child meets it with the face and neck. Children under 13 ride in the back, never a
rear-facing baby seat in front of an airbag, drivers keep about 25 cm (two hand spans) from the steering wheel
(NHTSA airbag safety).
    python fisabil/cine/shorts/s109_airbag.py sheet - OUT.png [a b] | render VO_DIR OUT.mp4
"""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from apr_kit import *                                      # noqa: F401,F403
from s39_balcony import kid
from s99_baby_lap import cabin, parent, cs, SX, SYt

SCRIPT = os.path.join(HERE, "films", "shorts", "S109_airbag.md")
PRE = "FS-P109"; SECTION = {3, 6, 10}
AB = (810, 1090); KS3 = 1.6


def airbag(c, k, a=1.0, color=WHITE, r=230):
    if k <= 0: return
    rr = r * eout(k)
    p = skia.Path(); p.addOval(skia.Rect.MakeLTRB(AB[0] - 2 * rr, AB[1] - rr, AB[0], AB[1] + rr)); fill(c, p, (230, 230, 240), 0.9 * a); stroke(c, p, color, 6, a, glow=0.8)


def child_seat(c, t, dx=0.0, fear=0.0, lean=0.0):
    h = (SX - 120 + dx, SYt - 10)
    kid(c, h, KS3, t, lean=lean, feet=((SX + 40 + dx * 0.4, SYt + 70), (SX + 60 + dx * 0.4, SYt + 70)), fear=fear, gaze=0.6)
    return (h[0] + 60 * math.sin(math.radians(lean)), h[1] - 104 * KS3)


def shot(c, i, u, d, t):
    C = lambda s, *a, **k: caption(c, u, d, s, *a, **k)
    c.save()
    if i == 0:                                   # your small child sits in front next to you... and the car crashed
        hit = seg(u, 0.75 * d, 0.82 * d)
        cam(c, 1.0, CX, 1180, t=t, shake=12 * hit); cabin(c, t, 1.0 - hit)
        child_seat(c, t)
        if hit > 0: c.drawPaint(skia.Paint(Color=col(WHITE, 0.4 * hit * (1 - seg(u, 0.82 * d, d)))))
    elif i == 1:                                 # and the airbag opened in his face
        k = seg(u, 0.05 * d, 0.3 * d)
        cam(c, 1.0, CX, 1180, t=t, shake=6 * (1 - seg(u, 0.0, 0.5 * d))); cabin(c, t, 0.0)
        hd = child_seat(c, t, dx=lerp(0, 140, k), lean=lerp(0, 25, k), fear=1.0)
        airbag(c, k, color=RED)
        if k >= 1: glow_blob(c, AB[0] - 330, AB[1], 140, RED, 0.5)
    elif i == 2:                                 # the airbag fills with gas in less than a blink
        cam(c, 1.0, CX, 1150, t=t); dark(c)
        k = seg(u, 0.1 * d, 0.2 * d)
        p = skia.Path(); p.addRoundRect(skia.Rect.MakeLTRB(800, 900, 1000, 1400), 20, 20); fill(c, p, (36, 40, 52), 1.0); stroke(c, p, WHITE, 5, 1.0, glow=0.3)
        rr = 260 * eout(k); ab = skia.Path(); ab.addOval(skia.Rect.MakeLTRB(800 - 2 * rr, 1150 - rr, 800, 1150 + rr)); fill(c, ab, (230, 230, 240), 0.9); stroke(c, ab, WHITE, 6, 1.0, glow=0.8)
        bl = seg(u, 0.1 * d, 0.6 * d); op = abs(math.cos(math.pi * bl))
        ex, ey = 260, 760
        eye = skia.Path(); eye.moveTo(ex - 110, ey); eye.quadTo(ex, ey - 80 * op, ex + 110, ey); eye.quadTo(ex, ey + 80 * op, ex - 110, ey); eye.close()
        fill(c, eye, WHITE, 1.0)
        if op > 0.2: fill(c, circle(ex, ey, 34 * op), (24, 26, 32), 1.0)
    elif i == 3:                                 # and it comes out faster than 200 km/h
        cam(c, 1.0, CX, 1150, t=t); dark(c)
        p = skia.Path(); p.addRoundRect(skia.Rect.MakeLTRB(800, 900, 1000, 1400), 20, 20); fill(c, p, (36, 40, 52), 1.0); stroke(c, p, WHITE, 5, 1.0, glow=0.3)
        ab = skia.Path(); ab.addOval(skia.Rect.MakeLTRB(280, 890, 800, 1410)); fill(c, ab, (230, 230, 240), 0.9); stroke(c, ab, WHITE, 6, 1.0, glow=0.8)
        k = seg(u, 0.1 * d, 0.4 * d)
        arrow(c, 760, 1150, lerp(760, 120, eout(k)), 1150, RED, 20, 1.0, head=56)
        for j in range(4): stroke(c, line((300 + 80 * j, 1060 + 60 * j), (180 + 80 * j, 1060 + 60 * j)), RED, 4, 0.5 * k, glow=0.5)
        label(c, "٢٠٠ كيلو في الساعة", CX, 1600, 80, RED, seg(u, 0.3 * d, 0.5 * d))
    elif i == 4:                                 # an adult meets it with his chest, so it protects him
        k = seg(u, 0.1 * d, 0.4 * d)
        cam(c, 1.0, CX, 1180, t=t); cabin(c, t, 0.0)
        parent(c, t, lean=lerp(0, 18, k), dx=lerp(0, 60, k))
        airbag(c, k, color=GREEN)
        check(c, CX, 1640, 50, seg(u, 0.6 * d, 0.8 * d))
    elif i == 5:                                 # but a small child meets it with his face and neck
        k = seg(u, 0.1 * d, 0.4 * d)
        cam(c, 1.0, CX, 1180, t=t); cabin(c, t, 0.0)
        child_seat(c, t, dx=lerp(0, 140, k), lean=lerp(0, 25, k), fear=1.0)
        airbag(c, k, color=RED)
        glow_blob(c, AB[0] - 360, AB[1] - 10, 160, RED, 0.5 * seg(k, 0.8, 1.0))
    elif i == 6:                                 # one: any child under thirteen sits in the back
        cam(c, 1.0, CX, 1180, t=t); cabin(c, t, 1.0)
        child_seat(c, t, dx=-1000)
        kid(c, (SX - 120, SYt - 10), KS3, t, a=0.0)
        rs = skia.Path(); rs.addRect(skia.Rect.MakeLTRB(90, SYt, 330, SYt + 60)); fill(c, rs, (50, 44, 60), 1.0); stroke(c, rs, ORANGE, 5, 1.0, glow=0.5)
        kid(c, (230, SYt - 10), KS3, t, feet=((310, SYt + 70), (330, SYt + 70)), gaze=0.4)
        label(c, "أقل من ١٣ سنة", CX, 1520, 66, GREEN, seg(u, 0.2 * d, 0.4 * d))
        check(c, CX, 1640, 50, seg(u, 0.6 * d, 0.8 * d))
    elif i == 7:                                 # two: never put a baby seat in front of an airbag
        cam(c, 1.0, CX, 1180, t=t); cabin(c, t, 1.0)
        cs(c, 520, SYt + 60, t, face=-1)
        airbag(c, 0.35 + 0.05 * math.sin(t * 6), color=RED, r=200)
        xmark(c, 540, 820, 60, seg(u, 0.3 * d, 0.5 * d), 1.0, w=14)
    elif i == 8:                                 # three: driving, keep about two hand spans from the wheel
        cam(c, 1.0, CX, 1180, t=t); cabin(c, t, 1.0)
        hp_ = parent(c, t, hands=((720, 1060), (730, 1040)))
        stroke(c, line((790, 900), (700, 1180)), WHITE, 16, 1.0, glow=0.5)
        ch = point(hp_, PS, 1, 0, 36, -80)
        stroke(c, line((ch[0] + 10, ch[1] - 10), (760, ch[1] - 10)), GREEN, 8, seg(u, 0.2 * d, 0.4 * d), glow=0.9)
        for x in (ch[0] + 10, 760): stroke(c, line((x, ch[1] - 30), (x, ch[1] + 10)), GREEN, 7, seg(u, 0.2 * d, 0.4 * d))
        label(c, "شبرين", (ch[0] + 760) / 2, ch[1] - 150, 62, GREEN, seg(u, 0.3 * d, 0.5 * d))
        check(c, CX, 1640, 50, seg(u, 0.6 * d, 0.8 * d))
    elif i == 9:                                 # what protects you... can hurt him
        cam(c, 1.0, CX, 1150, t=t); dark(c)
        figure(c, (300, 1300), 1.5, t, 1.0, facing=1)
        kid(c, (760, 1300), KS3, t, f=0, gaze=0.0)
        k = seg(u, 0.2 * d, 0.5 * d)
        for x, y, colr in ((300 + 180, 1300 - 120, GREEN), (760 + 180, 1300 - 150, RED)):
            rr = 120 * eout(k); p = skia.Path(); p.addOval(skia.Rect.MakeLTRB(x - rr, y - rr, x + rr * 0.6, y + rr)); fill(c, p, (230, 230, 240), 0.8); stroke(c, p, colr, 6, 1.0, glow=0.9)
    else:
        outro(c, u, d, i, t, teaser="بكره: خطر جديد")
    c.restore()

    if i == 0: C("ابنك الصغير قاعد قدام جنبك", -1.0, px=88)
    elif i == 1: C("والإيرباج فتح في وشه", 0.0, color=RED, px=96)
    elif i == 2: C("في أقل من رمشة عين", 0.0, color=YEL, px=98)
    elif i == 3: C("أسرع من ميتين كيلو في الساعة", 0.0, color=RED, px=80)
    elif i == 4: C("الكبير بيقابله بصدره", 0.0, color=GREEN, px=96)
    elif i == 5: C("الطفل بيقابله بوشه ورقبته", 0.0, color=RED, px=88)
    elif i == 6: step(c, u, 1); C("أقل من تلتاشر سنة… ورا", 0.3, color=GREEN, px=88)
    elif i == 7: step(c, u, 2); C("ما تحطش كرسي بيبي قدام إيرباج", 0.3, color=GREEN, px=76)
    elif i == 8: step(c, u, 3); C("بينك وبين الدريكسيون شبرين", 0.3, color=GREEN, px=82)
    elif i == 9: C("اللي بيحميك… ممكن يأذيه", 0.0, color=RED, px=90)


def cfg():
    return cfg_default("drive", sfx=[(when(0, 0.78), "drop", 0.12), (when(1, 0.1), "whoosh", 0.08)])


if __name__ == "__main__":
    run(sys.argv, shot, SCRIPT, PRE, SECTION, tag="s109", cfg=cfg)
