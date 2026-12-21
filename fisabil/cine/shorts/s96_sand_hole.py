# -*- coding: utf-8 -*-
"""Physics of Danger daily short J96: a deep hole in beach sand. Sand cannot stand as a vertical wall; the deeper the
hole, the more easily the wall slumps in. A cubic metre of wet sand weighs about two tonnes, so a buried child cannot
even expand the chest to breathe. Keep holes no deeper than the knees of the smallest child, never dig tunnels, and
if someone is buried do not stand on the rim: dig in from the side, fast (published sand-hole collapse case series;
national lifesaving guidance).
    python fisabil/cine/shorts/s96_sand_hole.py sheet - OUT.png [a b] | render VO_DIR OUT.mp4
"""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from apr_kit import *                                      # noqa: F401,F403
from s39_balcony import kid, KS

SCRIPT = os.path.join(HERE, "films", "shorts", "S96_sand_hole.md")
PRE = "FS-P096"; SECTION = {3, 6, 10}
SY_ = 1250; SANDC = (120, 96, 58); SANDD = (88, 70, 42); EDGE = (230, 200, 140)
HX0, HX1 = 400, 680                                        # hole walls


def scene(c, t, depth=420, fill_k=0.0, x0=HX0, x1=HX1, a=1.0, crumble=0.0, inside=None):
    dark(c); sky(c, t, 0.6)
    water(c, SY_ - 40, t, 0.6, amp=6, x0=900, x1=1700, fa=0.25)
    bot = SY_ + depth
    if inside: inside()
    p = skia.Path(); p.moveTo(-300, SY_); p.lineTo(x0, SY_); p.lineTo(x0, bot); p.lineTo(x1, bot); p.lineTo(x1, SY_); p.lineTo(1400, SY_)
    p.lineTo(1400, 2300); p.lineTo(-300, 2300); p.close(); fill(c, p, SANDC, a)
    e = skia.Path(); e.moveTo(-300, SY_); e.lineTo(x0, SY_); e.lineTo(x0, bot); e.lineTo(x1, bot); e.lineTo(x1, SY_); e.lineTo(1400, SY_)
    stroke(c, e, EDGE, 5, a, glow=0.4)
    for j in range(40):
        q = RND[j]; x = -300 + 1700 * q[0]; y = SY_ + 40 + 900 * q[1]
        if not (x0 < x < x1 and y < bot): fill(c, circle(x, y, 3), SANDD, a)
    if crumble > 0:
        for j in range(16):
            q = RND[20 + j]; ph = (t * 1.3 + q[0]) % 1.0
            x = x0 + 6 + 30 * q[1]; y = SY_ + 40 + (depth - 40) * ph
            fill(c, circle(x, y, 5), EDGE, crumble * a * (1 - ph * 0.5))
            x = x1 - 6 - 30 * q[2]; fill(c, circle(x, y, 5), EDGE, crumble * a * (1 - ph * 0.5))
    if fill_k > 0:                                          # the left wall slumps into the hole
        k = smooth(fill_k)
        top = SY_ + 260
        s = skia.Path(); s.moveTo(x0 - 150 * k, SY_ + 40 * k); s.lineTo(x0, SY_)
        s.quadTo(x0 + 40 * (1 - k), lerp(SY_ + 120, top, k), lerp(x0 + 30, x1, k), lerp(bot - 40, top + 20, k))
        s.lineTo(lerp(x0 + 30, x1, k), bot); s.lineTo(x0, bot); s.close()
        fill(c, s, SANDC, a); stroke(c, s, EDGE, 4, a, glow=0.3)
    return bot


def shot(c, i, u, d, t):
    C = lambda s, *a, **k: caption(c, u, d, s, *a, **k)
    c.save()
    if i == 0:                                   # kids dug a deep hole in the beach sand... and one went down inside
        k = smooth(seg(u, 0.1 * d, 0.7 * d))
        cam(c, 1.0, CX, 1250, t=t); bot = scene(c, t)
        kid(c, (540, lerp(SY_ - 57 * KS, bot - 57 * KS, k)), KS, t, gaze=0.3, hands=((500, SY_ - 10), None) if k < 0.6 else (None, None))
        kid(c, (820, SY_ - 57 * KS), KS, t, f=-1, gaze=-0.5, hands=(None, (740, SY_ - 30 + 10 * math.sin(t * 6))))
        stroke(c, line((740, SY_ - 30 + 10 * math.sin(t * 6)), (700, SY_ + 20)), ORANGE, 8, 1.0, glow=0.5)
    elif i == 1:                                 # and suddenly the wall fell on him
        k = seg(u, 0.1 * d, 0.6 * d)
        cam(c, 1.0, CX, 1250, t=t, shake=8 * seg(k, 0.0, 0.3) * (1 - seg(k, 0.6, 1.0)))
        bot = SY_ + 420
        scene(c, t, fill_k=k, inside=lambda: kid(c, (560, bot - 57 * KS), KS, t, fear=1.0, gaze=-0.5, hands=((520, bot - 260), (600, bot - 270))))
        kid(c, (820, SY_ - 57 * KS), KS, t, f=-1, gaze=-0.6, fear=k)
        if k > 0.3: c.drawPaint(skia.Paint(Color=col(RED, 0.15 * seg(k, 0.3, 0.5))))
    elif i == 2:                                 # sand does not hold itself up as a standing wall
        cam(c, 1.3, 420, 1450, t=t); scene(c, t, crumble=1.0)
        stroke(c, line((HX0 - 2, SY_ + 10), (HX0 - 2, SY_ + 410)), RED, 4, 0.8, glow=0.6, dash=(16, 12))
    elif i == 3:                                 # the deeper the hole, the easier the wall falls
        k = smooth(seg(u, 0.0, 0.8 * d))
        cam(c, 1.0, CX, 1300, t=t); dp = lerp(160, 560, k)
        scene(c, t, depth=dp, crumble=k)
        if k > 0.5:
            cr = skia.Path(); cr.moveTo(HX0 - 150, SY_); cr.lineTo(HX0 - 110, SY_ + 120); cr.lineTo(HX0 - 70, SY_ + 260); cr.lineTo(HX0 - 10, SY_ + dp - 40)
            stroke(c, cr, RED, 5, seg(k, 0.5, 0.8), glow=0.8)
        stroke(c, line((HX1 + 60, SY_), (HX1 + 60, SY_ + dp)), YEL, 6, 1.0, glow=0.6)
        for yy in (SY_, SY_ + dp): stroke(c, line((HX1 + 42, yy), (HX1 + 78, yy)), YEL, 6, 1.0)
    elif i == 4:                                 # a cubic metre of wet sand weighs about two tonnes
        cam(c, 1.0, CX, 1150, t=t); dark(c); floor(c, FL)
        k = eout(seg(u, 0.05 * d, 0.35 * d))
        s = 300; x0 = CX - s / 2; y1 = lerp(800, FL - 60, k)
        f = skia.Path(); f.addRect(skia.Rect.MakeLTRB(x0, y1 - s, x0 + s, y1)); fill(c, f, SANDC, 1.0); stroke(c, f, EDGE, 6, 1.0, glow=0.5)
        tp = skia.Path(); tp.moveTo(x0, y1 - s); tp.lineTo(x0 + 80, y1 - s - 70); tp.lineTo(x0 + s + 80, y1 - s - 70); tp.lineTo(x0 + s, y1 - s); tp.close(); fill(c, tp, EDGE, 0.8)
        sd = skia.Path(); sd.moveTo(x0 + s, y1); sd.lineTo(x0 + s + 80, y1 - 70); sd.lineTo(x0 + s + 80, y1 - s - 70); sd.lineTo(x0 + s, y1 - s); sd.close(); fill(c, sd, SANDD, 1.0)
        pl = skia.Path(); pl.addRect(skia.Rect.MakeLTRB(x0 - 80, FL - 60, x0 + s + 160, FL)); fill(c, pl, (40, 44, 56), 1.0); stroke(c, pl, WHITE, 5, 1.0, glow=0.4)
        label(c, "متر مكعب", CX + 40, y1 - s - 130, 66, EDGE, seg(u, 0.1 * d, 0.3 * d))
        label(c, "طنين", CX + 40, FL + 120, 110, RED, seg(u, 0.4 * d, 0.6 * d))
        if k > 0.98: glow_blob(c, CX, FL - 30, 260, RED, 0.3)
    elif i == 5:                                 # so whoever is under it can't even take a breath
        cam(c, 1.5, 560, 1450, t=t); bot = SY_ + 420
        scene(c, t, fill_k=1.0, inside=lambda: kid(c, (560, bot - 57 * KS), KS, t, fear=1.0, gaze=0.0))
        for j, x in enumerate((470, 560, 650)):
            q = (t * 1.2 + j / 3) % 1.0
            arrow(c, x, SY_ + 300 + 40 * q, x, SY_ + 380 + 40 * q, RED, 8, 0.8, head=22)
        hd = (560, bot - 57 * KS - 104 * KS)
        glow_blob(c, hd[0], hd[1], 120, RED, 0.25 + 0.1 * math.sin(t * 6))
    elif i == 6:                                 # one: the hole no deeper than the knee of the smallest child
        cam(c, 1.0, CX, 1250, t=t)
        dp = 75; bot = scene(c, t, depth=dp)
        kid(c, (540, bot - 57 * KS), KS, t, gaze=0.3, hands=((480, bot - 160), (600, bot - 160)))
        stroke(c, line((HX1 + 60, bot), (HX1 + 60, SY_)), GREEN, 8, 1.0, glow=0.8)
        for yy in (bot, SY_): stroke(c, line((HX1 + 40, yy), (HX1 + 80, yy)), GREEN, 7, 1.0)
        label(c, "ركبة", HX1 + 170, SY_ - 70, 72, GREEN, seg(u, 0.3 * d, 0.5 * d))
        check(c, 860, 1000, 45, seg(u, 0.6 * d, 0.8 * d))
    elif i == 7:                                 # two: never dig a tunnel in the sand
        k = seg(u, 0.4 * d, 0.8 * d)
        cam(c, 1.0, CX, 1300, t=t); scene(c, t, depth=0, x0=HX0, x1=HX0)
        tn = skia.Path(); tn.addRoundRect(skia.Rect.MakeLTRB(260, SY_ + 150, 860, SY_ + 330), 80, 80); fill(c, tn, (16, 14, 12), 1.0)
        stroke(c, tn, EDGE, 4, 1.0, glow=0.3)
        roof = skia.Path(); roof.addRect(skia.Rect.MakeLTRB(400, SY_ + 30 + 160 * ein(k), 720, SY_ + 150 + 160 * ein(k))); fill(c, roof, SANDC, 1.0 * seg(k, 0.0, 0.05)); stroke(c, roof, EDGE, 4, seg(k, 0.0, 0.05), glow=0.6)
        xmark(c, CX, 1000, 60, seg(u, 0.75 * d, 0.92 * d), 1.0, w=14)
    elif i == 8:                                 # three: if someone is buried, don't stand on the rim; dig in from the side, fast
        cam(c, 1.0, CX, 1300, t=t); bot = SY_ + 420
        scene(c, t, fill_k=1.0, inside=lambda: kid(c, (560, bot - 57 * KS), KS, t, fear=0.6))
        rim = skia.Path(); rim.addRect(skia.Rect.MakeLTRB(HX0 - 130, SY_ - 10, HX1 + 130, SY_ + 10)); fill(c, rim, RED, 0.35 + 0.15 * math.sin(t * 6))
        x = 950; hp_ = (x, SY_ - 60)
        figure(c, hp_, 1.6, t, 1.0, facing=-1, lean=35, feet=((x + 40, SY_), (x + 100, SY_)), knee=(1, 1),
               hands=((830 + 20 * math.sin(t * 8), SY_ + 20), (860 + 20 * math.sin(t * 8 + 1), SY_ + 30)))
        for j in range(5):
            q = (t * 2 + j / 5) % 1.0
            fill(c, circle(880 + 120 * q, SY_ + 40 - 200 * q * (1 - q) * 2, 8), EDGE, 1 - q)
        check(c, 300, 1000, 45, seg(u, 0.7 * d, 0.9 * d))
    elif i == 9:                                 # a game on the beach... can become a trap
        cam(c, lerp(0.95, 1.25, smooth(seg(u, 0.0, d))), 540, 1380, t=t); scene(c, t, crumble=0.6)
        b = skia.Path(); b.moveTo(780, SY_); b.lineTo(800, SY_ - 120); b.lineTo(890, SY_ - 120); b.lineTo(910, SY_); b.close(); fill(c, b, RED, 1.0)
        stroke(c, line((940, SY_ - 10), (990, SY_ - 200)), ORANGE, 8, 1.0, glow=0.5)
        glow_blob(c, 540, SY_ + 200, 260, RED, 0.25 + 0.1 * math.sin(t * 3))
    else:
        outro(c, u, d, i, t, teaser="بكره: خطر جديد")
    c.restore()

    if i == 0: C("حفرة عميقة في رملة الشط", -1.0, px=92)
    elif i == 1: C("وفجأة الحيطة وقعت عليه", 0.0, color=RED, px=92)
    elif i == 2: C("الرملة ما بتمسكش نفسها", 0.0, color=YEL, px=90)
    elif i == 3: C("كل ما الحفرة تعمق… تقع أسهل", 0.0, color=YEL, px=80)
    elif i == 4: C("متر مكعب رملة مبلولة", 0.0, color=RED, px=92)
    elif i == 5: C("ما يقدرش حتى ياخد نفسه", 0.0, color=RED, px=92)
    elif i == 6: step(c, u, 1); C("ما تعديش ركبة أصغر عيل", 0.3, color=GREEN, px=88)
    elif i == 7: step(c, u, 2); C("عمرك ما تعمل نفق", 0.3, color=GREEN, px=100)
    elif i == 8: step(c, u, 3); C("احفر من الجنب بسرعة", 0.3, color=GREEN, px=94)
    elif i == 9: C("لعبة على الشط… ممكن تبقى فخ", 0.0, color=RED, px=86)


def cfg():
    return cfg_default("dark", sfx=[(when(1, 0.2), "drop", 0.10)])


if __name__ == "__main__":
    run(sys.argv, shot, SCRIPT, PRE, SECTION, tag="s96", cfg=cfg)
