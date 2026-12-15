# -*- coding: utf-8 -*-
"""Physics of Danger daily short J59: a thin plastic bag next to a sleeping baby. When the baby breathes in, the film is
pulled onto the mouth and nose; thin plastic clings and seals the air out, silently, and a baby cannot pull it off.
Rules: knot bags and keep them high, take plastic covers off mattresses, nothing loose in the cot, throw dry-cleaning
bags away at once.
    python fisabil/cine/shorts/s59_bag.py sheet - OUT.png [a b] | render - OUT.mp4 | render VO_DIR OUT.mp4
"""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from neon_short import *                                   # noqa: F401,F403
from s23_heater import mol

SCRIPT = os.path.join(HERE, "films", "shorts", "S59_plastic_bag.md")
PRE = "FS-P059"; SECTION = {3, 6, 10}
MY = FL - 380                                               # mattress top
C0, C1 = 200, 900
BAGC = (200, 220, 255)
BS = 1.1                                                    # baby scale
HEAD = (C0 + 150, MY - 40)                                  # baby head centre when lying (head to the left)


def crib(c, a=1.0, cover=0.0, front=True):
    dark(c); floor(c, FL, a)
    for k in range(9): stroke(c, line((-200, 560 + k * 100), (W + 200, 560 + k * 100)), DIM, 2, 0.08 * a, glow=0, core=False)
    m = skia.Path(); m.addRoundRect(skia.Rect.MakeLTRB(C0, MY, C1, MY + 70), 14, 14); fill(c, m, (40, 44, 70), a); stroke(c, m, CYAN, 5, a, glow=0.5)
    if cover > 0:
        cv = skia.Path(); cv.addRoundRect(skia.Rect.MakeLTRB(C0 - 6, MY - 6, C0 + (C1 - C0 + 12) * cover, MY + 76), 16, 16)
        fill(c, cv, BAGC, 0.18 * a); stroke(c, cv, BAGC, 4, a, glow=1.0)
    for x in (C0 - 20, C1 + 20): stroke(c, line((x, MY - 320), (x, FL)), WHITE, 12, a, glow=0.3)
    stroke(c, line((C0 - 20, MY + 90), (C1 + 20, MY + 90)), WHITE, 8, a, glow=0.2)
    if front:
        stroke(c, line((C0 - 20, MY - 300), (C1 + 20, MY - 300)), WHITE, 8, 0.7 * a, glow=0.2)
        for x in range(C0 + 40, C1, 70): stroke(c, line((x, MY - 300), (x, MY + 90)), WHITE, 5, 0.35 * a, glow=0.1)


def baby(c, t, a=1.0, breath=1.0, arms=0.0):
    """Swaddled baby lying on its back, head to the left. breath = gentle breathing arcs; arms = weak waving."""
    hx, hy = HEAD
    br = 1 + 0.03 * math.sin(t * 2.8) * breath
    bd = skia.Path(); bd.addRoundRect(skia.Rect.MakeLTRB(hx + 30, hy - 40 * br, hx + 270, hy + 44), 40, 40)
    fill(c, bd, (245, 240, 232), a); stroke(c, bd, WHITE, 5, a, glow=0.4)
    bl = skia.Path(); bl.addRoundRect(skia.Rect.MakeLTRB(hx + 110, hy - 46 * br, hx + 280, hy + 48), 40, 40)
    fill(c, bl, (90, 140, 200), a); stroke(c, bl, CYAN, 5, a, glow=0.6)
    for k_ in (-1, 1):
        w = arms * 22 * math.sin(t * 5 + k_)
        stroke(c, line((hx + 80, hy - 10), (hx + 50 + w, hy - 60 - 20 * arms)), WHITE, 14, a * (0.4 + 0.6 * arms) if arms > 0 else 0.0, glow=0.2)
    c.drawCircle(hx, hy, 50, skia.Paint(AntiAlias=True, Color=col((245, 240, 232), a)))
    stroke(c, circle(hx, hy, 50), WHITE, 5, a, glow=0.4)
    for ex in (-14, 14): stroke(c, line((hx + ex - 7, hy - 16), (hx + ex + 7, hy - 16)), (20, 20, 28), 4, a, glow=0, core=False)
    if breath > 0:
        for j in range(2):
            ph = (t * 0.45 + j / 2) % 1.0; r = 30 + 60 * ph
            arc = skia.Path(); arc.addArc(skia.Rect.MakeLTRB(hx - r, hy - 70 - r, hx + r, hy - 70 + r), 220, 100)
            stroke(c, arc, CYAN, 5, breath * a * (1 - ph), glow=0.8)


def bag(c, x, y, t, a=1.0, cling=0.0, knot=0.0, s=1.0):
    """Thin plastic bag lying at (x, y). cling 0..1 = stretched over the baby's head."""
    if cling > 0:
        hx, hy = HEAD; r = 86
        p = skia.Path(); p.addOval(skia.Rect.MakeLTRB(hx - r - 10, hy - r - 14, hx + r + 30, hy + r + 4))
        fill(c, p, BAGC, 0.28 * cling * a); stroke(c, p, BAGC, 5, cling * a, glow=1.0)
        for j in range(3): stroke(c, line((hx - 60 + 40 * j, hy - r), (hx - 40 + 40 * j, hy + r - 10)), WHITE, 2, 0.4 * cling * a, glow=0.3, core=False)
    if cling < 1:
        c.save(); c.translate(x, y); c.scale(s, s)
        p = skia.Path(); p.moveTo(-90, 0); p.quadTo(-110, -120, -60, -170); p.lineTo(-40, -230); p.lineTo(-20, -170); p.lineTo(20, -170)
        p.lineTo(40, -230); p.lineTo(60, -170); p.quadTo(110, -120, 90, 0); p.close()
        aa = a * (1 - cling)
        fill(c, p, BAGC, 0.18 * aa); stroke(c, p, BAGC, 5, aa, glow=1.0)
        stroke(c, line((-30, -20), (-10, -150)), WHITE, 2, 0.4 * aa, glow=0.2, core=False)
        if knot > 0:
            c.drawCircle(0, -200, 24, skia.Paint(AntiAlias=True, Color=col(BAGC, knot * aa)))
        c.restore()


def shot(c, i, u, d, t):
    C = lambda s, *a, **k: caption(c, u, d, s, *a, **k)
    c.save()
    if i == 0:                                   # a thin plastic bag, next to the sleeping baby
        k = smooth(seg(u, 0.0, d))
        cam(c, lerp(1.1, 1.35, k), 520, MY - 60, t=t); crib(c)
        baby(c, t)
        bag(c, 640, MY, t, s=0.9)
    elif i == 1:                                 # the bag stuck to his face
        k = smooth(seg(u, 0.1 * d, 0.7 * d))
        cam(c, 1.6, HEAD[0] + 120, MY - 60, t=t); crib(c)
        baby(c, t, breath=1 - k)
        bag(c, lerp(640, HEAD[0] + 60, k), MY, t, s=0.9 * (1 - 0.5 * k), cling=seg(u, 0.55 * d, 0.8 * d))
    elif i == 2:                                 # and without a sound... he stopped breathing
        k = smooth(seg(u, 0.1 * d, 0.8 * d))
        cam(c, 1.1, 540, MY - 40, t=t); crib(c)
        baby(c, t, breath=0.0); bag(c, 0, 0, t, cling=1.0)
        p = skia.Path(); p.moveTo(160, 640)
        for m in range(1, 81):
            f = m / 80; amp = 70 * max(0.0, 1 - k * 1.4 + (1 - f) * 0.4 * k) if f < 1 else 0
            amp = 70 * clamp(1 - k * (0.3 + f * 1.4))
            p.lineTo(lerp(160, 920, f), 640 - amp * math.sin(f * 30 - t * 4))
        stroke(c, p, CYAN, 6, 1.0, glow=1.0)
    elif i == 3:                                 # breathing in, the baby pulls the bag onto mouth and nose
        k = 0.5 + 0.5 * math.sin(t * 2.4)
        cam(c, 1.0, CX, 1100, t=t); dark(c)
        hx, hy = 400, 1100
        c.drawCircle(hx, hy, 230, skia.Paint(AntiAlias=True, Color=col((245, 240, 232))))
        stroke(c, circle(hx, hy, 230), WHITE, 6, 1.0, glow=0.4)
        for ex in (-70, 70): c.drawCircle(hx + 30, hy - 40 + 0 * ex, 0, skia.Paint())
        nose = skia.Path(); nose.moveTo(hx + 225, hy - 40); nose.quadTo(hx + 270, hy, hx + 228, hy + 20); stroke(c, nose, WHITE, 6, 1.0, glow=0.3)
        stroke(c, line((hx + 200, hy + 80), (hx + 222, hy + 80)), (20, 20, 28), 10, 1.0, glow=0, core=False)
        fx = lerp(780, hx + 272, k)
        film = skia.Path(); film.moveTo(fx + 80, 760); film.quadTo(fx - 40, hy + 30, fx + 80, 1440)
        fill(c, film, BAGC, 0.15); stroke(c, film, BAGC, 6, 1.0, glow=1.0)
        for j in range(3): arrow(c, fx + 260, hy - 60 + 60 * j, fx + 120, hy - 60 + 60 * j, CYAN, 6, k, head=16)
    elif i == 4:                                 # thin plastic sticks, and shuts the air out
        cam(c, 1.0, CX, 1100, t=t); dark(c)
        hx, hy = 400, 1100
        c.drawCircle(hx, hy, 230, skia.Paint(AntiAlias=True, Color=col((245, 240, 232))))
        stroke(c, circle(hx, hy, 230), WHITE, 6, 1.0, glow=0.4)
        film = skia.Path(); film.addArc(skia.Rect.MakeLTRB(hx - 250, hy - 250, hx + 252, hy + 252), -80, 160)
        stroke(c, film, BAGC, 10, seg(u, 0.0, 0.3 * d), glow=1.2)
        for j in range(5):
            ph = (t * 0.7 + j / 5) % 1.0; y = 860 + 110 * j
            x = 980 - 300 * (ph if ph < 0.6 else 0.6 - (ph - 0.6) * 1.5)
            mol(c, x, y, "O2", 0.9, a=math.sin(ph * math.pi))
        xmark(c, 860, 1560, 45, seg(u, 0.55 * d, 0.75 * d))
    elif i == 5:                                 # and the baby can't pull it off on his own
        k = seg(u, 0.0, d)
        cam(c, 1.6, HEAD[0] + 120, MY - 60, t=t); crib(c)
        baby(c, t, breath=0.0, arms=1.0 - 0.6 * k); bag(c, 0, 0, t, cling=1.0)
    elif i == 6:                                 # one: tie a knot in the bag and put it up high
        k1 = smooth(seg(u, 0.05 * d, 0.35 * d)); k2 = smooth(seg(u, 0.4 * d, 0.8 * d))
        cam(c, 1.0, CX, 1100, t=t); dark(c); floor(c, FL)
        sh = skia.Path(); sh.addRect(skia.Rect.MakeLTRB(380, 760, 760, 780)); stroke(c, sh, WHITE, 6, 1.0, glow=0.3)
        bag(c, lerp(300, 570, k2), lerp(1500, 760, k2), t, knot=k1, s=lerp(1.0, 0.7, k2))
        check(c, 850, 1100, 45, seg(u, 0.8 * d, 0.95 * d))
    elif i == 7:                                 # two: take the plastic cover off the mattress
        k = smooth(seg(u, 0.1 * d, 0.8 * d))
        cam(c, 1.1, 540, MY - 40, t=t); crib(c, cover=1.0 - k, front=False)
        check(c, 540, MY - 420, 45, seg(u, 0.8 * d, 0.95 * d))
    elif i == 8:                                 # three: the cot stays bare, no bags, nothing loose
        k = smooth(seg(u, 0.1 * d, 0.6 * d))
        cam(c, 1.1, 540, MY - 40, t=t); crib(c)
        baby(c, t)
        bag(c, 720, MY, t, a=1 - k, s=0.7)
        c.drawCircle(820, MY - 40, 40, skia.Paint(AntiAlias=True, Color=col(ORANGE, 0.7 * (1 - k))))
        pl = skia.Path(); pl.addRoundRect(skia.Rect.MakeLTRB(560, MY - 50, 680, MY), 20, 20); fill(c, pl, (220, 220, 235), 0.8 * (1 - k))
        check(c, 540, MY - 420, 45, seg(u, 0.75 * d, 0.92 * d))
    elif i == 9:                                 # and the cover from the dry cleaner's goes straight in the bin
        k = smooth(seg(u, 0.1 * d, 0.7 * d))
        cam(c, 1.0, CX, 1100, t=t); dark(c); floor(c, FL)
        bn = skia.Path(); bn.moveTo(700, FL - 300); bn.lineTo(730, FL); bn.lineTo(930, FL); bn.lineTo(960, FL - 300); stroke(c, bn, WHITE, 8, 1.0, glow=0.4)
        gx, gy = lerp(300, 830, k), lerp(900, FL - 200, k * k)
        stroke(c, line((gx, gy - 160), (gx, gy - 120)), WHITE, 6, 1.0 - 0.8 * k)
        gb = skia.Path(); gb.moveTo(gx, gy - 120); gb.lineTo(gx - 120 * (1 - 0.7 * k), gy - 60); gb.lineTo(gx - 110 * (1 - 0.7 * k), gy + 340 * (1 - 0.7 * k)); gb.lineTo(gx + 110 * (1 - 0.7 * k), gy + 340 * (1 - 0.7 * k)); gb.lineTo(gx + 120 * (1 - 0.7 * k), gy - 60); gb.close()
        fill(c, gb, BAGC, 0.15); stroke(c, gb, BAGC, 5, 1.0, glow=1.0)
        check(c, 830, 1100, 45, seg(u, 0.8 * d, 0.95 * d))
    else:
        outro(c, u, d, i, t, teaser="بكره: خطر جديد")
    c.restore()

    if i == 0: C("كيس بلاستيك جنب البيبي", -1.0, px=96)
    elif i == 1: C("الكيس لزق على وشه", 0.0, color=RED, px=104)
    elif i == 2: C("ومن غير ولا صوت… ما بقاش بيتنفس", 0.0, color=RED, px=80)
    elif i == 3: C("بيسحب الكيس على بقه ومناخيره", 0.0, color=YEL, px=84)
    elif i == 4: C("البلاستيك بيلزق… ويقفل على الهوا", 0.0, color=RED, px=82)
    elif i == 5: C("وما يقدرش يشيله لوحده", 0.0, color=RED, px=96)
    elif i == 6: step(c, u, 1); C("اعمل عقدة… وحطه في مكان عالي", 0.3, color=GREEN, px=84)
    elif i == 7: step(c, u, 2); C("شيل البلاستيك من على المرتبة", 0.3, color=GREEN, px=86)
    elif i == 8: step(c, u, 3); C("سرير البيبي يبقى فاضي", 0.3, color=GREEN, px=96)
    elif i == 9: C("كيس الهدوم… يترمي على طول", 0.0, color=CYAN, px=92)


def cfg():
    return cfg_default("tense", sfx=[])


if __name__ == "__main__":
    run(sys.argv, shot, SCRIPT, PRE, SECTION, tag="s59", cfg=cfg)
