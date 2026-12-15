# -*- coding: utf-8 -*-
"""Physics of Danger daily short J76: slipping on wet bathroom tiles. A thin film of water between the foot and the
tile lubricates the contact and cuts friction sharply; the foot shoots forward, the body falls back before the arms can
react, and the head comes down fast on a hard edge, the whole blow in a fraction of a second.
Rules: a non-slip mat inside and outside the shower; a grab bar by the shower, hold it stepping in and out; dry the feet
and the floor, no rushing; a shower chair for the elderly.
    python fisabil/cine/shorts/s76_bathslip.py sheet - OUT.png [a b] | render - OUT.mp4 | render VO_DIR OUT.mp4
"""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from neon_short import *                                   # noqa: F401,F403
import numpy as np

SCRIPT = os.path.join(HERE, "films", "shorts", "S76_bath_slip.md")
PRE = "FS-P076"; SECTION = {3, 6, 10}
TUBX0, TUBX1, TUBY = 60, 420, FL - 260                      # bathtub (left) and its rim height
_R = np.random.default_rng(76).random((80, 4))


def bathroom(c, t, wet=1.0, mats=0.0, bar=0.0, a=1.0):
    dark(c)
    wl = skia.Path(); wl.addRect(skia.Rect.MakeLTRB(-2000, -2000, 4000, FL)); fill(c, wl, (24, 30, 38), a)
    for k in range(-10, 20): stroke(c, line((k * 120, FL - 1200), (k * 120, FL)), DIM, 2, 0.12 * a, glow=0)
    for k in range(10): stroke(c, line((-2000, FL - 120 * k), (4000, FL - 120 * k)), DIM, 2, 0.12 * a, glow=0)
    floor(c, FL, a)
    tub = skia.Path(); tub.addRoundRect(skia.Rect.MakeLTRB(TUBX0, TUBY, TUBX1, FL), 30, 30); fill(c, tub, (40, 44, 56), a); stroke(c, tub, WHITE, 7, a)
    stroke(c, line((TUBX0 + 20, TUBY + 30), (TUBX1 - 20, TUBY + 30)), CYAN, 4, 0.5 * a, glow=0.3)
    sh = skia.Path(); sh.moveTo(TUBX0 + 60, TUBY - 700); sh.lineTo(TUBX0 + 60, TUBY - 760); sh.lineTo(TUBX0 + 160, TUBY - 760); stroke(c, sh, WHITE, 8, a)
    if wet > 0.01:
        for j in range(14):
            q = _R[j]; x = TUBX1 + 20 + 560 * q[0]
            e = skia.Path(); e.addOval(skia.Rect.MakeLTRB(x - 40 - 30 * q[1], FL - 6, x + 40 + 30 * q[1], FL + 10)); fill(c, e, CYAN, 0.35 * wet * a)
    if mats > 0.01:
        for (x0, x1, y0) in ((TUBX0 + 30, TUBX1 - 30, FL - 60), (TUBX1 + 20, TUBX1 + 300, FL - 12)):
            m = skia.Path(); m.addRoundRect(skia.Rect.MakeLTRB(x0, y0 - 14 + (0 if y0 == FL - 12 else 0), x1, y0 + 12), 8, 8); fill(c, m, GREEN, 0.5 * mats * a); stroke(c, m, GREEN, 4, mats * a, glow=0.6)
            for j in range(int((x1 - x0) / 30)): c.drawCircle(x0 + 15 + 30 * j, y0, 5, skia.Paint(AntiAlias=True, Color=col(WHITE, 0.6 * mats * a)))
    if bar > 0.01:
        stroke(c, line((TUBX1 + 40, FL - 560), (TUBX1 + 40, FL - 300)), YEL, 16, bar * a, glow=0.8)
        for yy in (FL - 560, FL - 300): stroke(c, line((TUBX1 + 20, yy), (TUBX1 + 40, yy)), YEL, 12, bar * a, glow=0.6)


def faller(c, x, t, tip=0.0, slide=0.0, fear=0.0, hands=None):
    """Person facing right; slide pushes the front foot forward; tip (deg, negative = backwards) turns the whole body
    about the back foot."""
    piv = (x - 10, FL - 4)
    c.save(); c.translate(*piv); c.rotate(tip); c.translate(-piv[0], -piv[1])
    hp = hip(x)
    h = hands if hands is not None else (point(hp, PS, 1, -10, -60, -160 - 60 * fear), point(hp, PS, 1, -10, 90, -170 - 60 * fear))
    man(c, x, t, facing=1, lean=-6 * fear, fear=fear, gaze=0.2 - 0.6 * fear, feet=((x - 20, FL - 4), (x + 30 + 140 * slide, FL - 4 - 30 * slide)), hands=h)
    c.restore()
    head = (piv[0] + (hp[0] - piv[0]) * math.cos(math.radians(tip)) - (hp[1] - 220 - piv[1]) * math.sin(math.radians(tip)),
            piv[1] + (hp[0] - piv[0]) * math.sin(math.radians(tip)) + (hp[1] - 220 - piv[1]) * math.cos(math.radians(tip)))
    return head


def shot(c, i, u, d, t):
    C = lambda s, *a, **k: caption(c, u, d, s, *a, **k)
    c.save()
    if i == 0:                                   # stepping out of the shower, the tiles wet
        k = smooth(seg(u, 0.1 * d, 0.9 * d))
        cam(c, lerp(1.0, 1.2, k), 520, 1250, t=t); bathroom(c, t)
        man(c, lerp(300, 560, k), t, facing=1, walk=0.6 * (k < 0.98), gaze=0.3)
        for j in range(6):
            ph = (t * 1.5 + j / 6) % 1.0
            c.drawCircle(TUBX0 + 80 + 20 * j, TUBY - 690 + 500 * ph, 5, skia.Paint(AntiAlias=True, Color=col(CYAN, 0.7)))
    elif i == 1:                                 # your foot slipped all at once
        k = seg(u, 0.1 * d, 0.45 * d)
        cam(c, 1.35, 560, 1300, t=t); bathroom(c, t)
        faller(c, 600, t, tip=-18 * ein(k), slide=eout(k), fear=k)
        arrow(c, 660, FL + 50, 860, FL + 50, YEL, 8, k, head=24)
    elif i == 2:                                 # and your head hit the edge of the tub
        k = seg(u, 0.0, 0.35 * d)
        cam(c, 1.2, 480, 1300, t=t, shake=seg(u, 0.32 * d, 0.4 * d) * (1 - seg(u, 0.4 * d, 0.8 * d))); bathroom(c, t)
        head = faller(c, 600, t, tip=-18 - 16 * ein(k), slide=1.0, fear=1.0)
        if k >= 1: glow_blob(c, TUBX1 - 10, TUBY, 200, RED, 0.6 * (1 - seg(u, 0.4 * d, d)))
    elif i == 3:                                 # the thin film of water between foot and tile cuts the friction
        k = smooth(seg(u, 0.1 * d, 0.5 * d))
        cam(c, 1.0, CX, 1150, t=t); dark(c)
        for (y, film) in ((950, 0.0), (1450, 1.0)):
            tl = skia.Path(); tl.addRect(skia.Rect.MakeLTRB(100, y, 980, y + 120)); fill(c, tl, (200, 210, 220), 0.25); stroke(c, tl, WHITE, 5)
            ft = skia.Path(); ft.addRoundRect(skia.Rect.MakeLTRB(260, y - 150 - 30 * film * k, 760, y - 30 * film * k), 70, 70); fill(c, ft, (226, 196, 170)); stroke(c, ft, WHITE, 5)
            if film:
                wf = skia.Path(); wf.addRect(skia.Rect.MakeLTRB(200, y - 30 * k, 840, y)); fill(c, wf, CYAN, 0.6 * k)
            arrow(c, 520, y + 60, 520 - (320 if not film else lerp(320, 70, k)), y + 60, YEL, 12, 1.0, head=32)
        check(c, 900, 880, 40, 1.0); xmark(c, 900, 1380, 40, k)
    elif i == 4:                                 # the foot shoots forward and the body falls back before you can catch it
        k = seg(u, 0.05 * d, 0.7 * d)
        cam(c, 1.2, 520, 1300, t=t); bathroom(c, t)
        faller(c, 600, t, tip=-34 * ein(k), slide=eout(min(1, 2 * k)), fear=1.0)
        arrow(c, 660, FL + 50, 880, FL + 50, YEL, 8, 1.0, head=24)
        arc = skia.Path(); arc.addArc(skia.Rect.MakeLTRB(330, FL - 520, 870, FL + 20), -90, -34 * k); stroke(c, arc, RED, 8, 1.0, glow=1.0)
    elif i == 5:                                 # the head comes down fast on something hard; the blow lasts a split second
        k = seg(u, 0.05 * d, 0.5 * d)
        cam(c, 1.5, 440, 1220, t=t, shake=seg(u, 0.48 * d, 0.55 * d)); bathroom(c, t)
        head = faller(c, 600, t, tip=-34 * ein(k), slide=1.0, fear=1.0)
        if k < 1: arrow(c, head[0] + 80, head[1] - 60, head[0] + 20, head[1] + 60, RED, 9, 1.0, head=26)
        glow_blob(c, TUBX1 - 10, TUBY, 220, RED, 0.7 * seg(u, 0.5 * d, 0.55 * d) * (1 - seg(u, 0.55 * d, 0.9 * d)))
    elif i == 6:                                 # one: a non-slip mat inside the shower and outside it
        k = smooth(seg(u, 0.1 * d, 0.5 * d))
        cam(c, 1.1, 460, 1260, t=t); bathroom(c, t, mats=k)
        check(c, 440, FL - 560, 44, seg(u, 0.6 * d, 0.8 * d))
    elif i == 7:                                 # two: fit a grab bar by the shower and hold it going in and out
        k = smooth(seg(u, 0.1 * d, 0.5 * d))
        cam(c, 1.2, 500, 1260, t=t); bathroom(c, t, mats=1.0, bar=1.0)
        hp = hip(560)
        man(c, 560, t, facing=-1, gaze=0.4, hands=(None, (lerp(500, TUBX1 + 52, k), lerp(FL - 300, FL - 440, k))))
        check(c, 560, FL - 700, 44, seg(u, 0.65 * d, 0.85 * d))
    elif i == 8:                                 # three: dry your feet and the floor, and don't rush
        k = smooth(seg(u, 0.05 * d, 0.7 * d))
        cam(c, 1.15, 520, 1260, t=t); bathroom(c, t, wet=1.0 - k, mats=1.0, bar=1.0)
        tw = skia.Path(); tw.addRoundRect(skia.Rect.MakeLTRB(lerp(480, 860, k) - 90, FL - 24, lerp(480, 860, k) + 90, FL), 10, 10); fill(c, tw, (90, 140, 220)); stroke(c, tw, WHITE, 4)
        man(c, 640, t, facing=1, lean=30, gaze=0.9, hands=(None, (lerp(480, 860, k), FL - 30)))
        check(c, 640, FL - 640, 44, seg(u, 0.75 * d, 0.92 * d))
    elif i == 9:                                 # and for the elderly, a chair in the shower protects them
        k = smooth(seg(u, 0.1 * d, 0.5 * d))
        cam(c, 1.15, 420, 1260, t=t); bathroom(c, t, wet=0.3, mats=1.0, bar=1.0)
        ch = skia.Path(); ch.addRect(skia.Rect.MakeLTRB(150, FL - 200, 340, FL - 180)); fill(c, ch, WHITE, 0.9 * k)
        for xx in (165, 325): stroke(c, line((xx, FL - 180), (xx, FL - 60)), WHITE, 8, k)
        hp = (245, FL - 210)
        if k > 0.3:
            figure(c, hp, PS, t, k, facing=1, lean=6, knee=(1, 1), feet=((330, FL - 62), (340, FL - 62)), gaze=0.2)
        check(c, 245, FL - 640, 44, seg(u, 0.6 * d, 0.8 * d))
    else:
        outro(c, u, d, i, t, teaser="بكره: خطر جديد")
    c.restore()

    if i == 0: C("خارج من الدش… والبلاط مبلول", -1.0, px=84)
    elif i == 1: C("رجلك اتزحلقت مرة واحدة", 0.0, px=94)
    elif i == 2: C("وراسك خبطت في حرف البانيو", 0.0, color=RED, px=86)
    elif i == 3: C("طبقة المية بتقلل الاحتكاك جدا", 0.0, color=YEL, px=82)
    elif i == 4: C("رجلك لقدام… وجسمك يقع لورا", 0.0, color=YEL, px=84)
    elif i == 5: C("الخبطة كلها في جزء من الثانية", 0.0, color=RED, px=82)
    elif i == 6: step(c, u, 1); C("دواسة ما بتتزحلقش جوه وبرّه", 0.3, color=GREEN, px=84)
    elif i == 7: step(c, u, 2); C("مسكة جنب الدش… واسند عليها", 0.3, color=GREEN, px=84)
    elif i == 8: step(c, u, 3); C("نشّف رجلك والأرض… وما تستعجلش", 0.3, color=GREEN, px=78)
    elif i == 9: C("الكبار في السن… كرسي جوه الدش", 0.0, color=CYAN, px=82)


def cfg():
    return cfg_default("tense", sfx=[(when(2, 0.35), "boom", 0.08)])


if __name__ == "__main__":
    run(sys.argv, shot, SCRIPT, PRE, SECTION, tag="s76", cfg=cfg)
