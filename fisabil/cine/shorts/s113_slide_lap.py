# -*- coding: utf-8 -*-
"""Physics of Danger daily short J113: going down a slide with a child on your lap. If the child's shoe catches on
the side of the slide, the foot stops while the adult, several times heavier, keeps sliding: the adult's momentum
twists the small leg (tibia fractures; AAP 2018 report on slide injuries, Jaramillo et al.). Let the child slide
alone, stand beside the slide rather than sliding with them, and choose a slide suited to the child's size.
    python fisabil/cine/shorts/s113_slide_lap.py sheet - OUT.png [a b] | render VO_DIR OUT.mp4
"""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from apr_kit import *                                      # noqa: F401,F403
from s39_balcony import kid
from s101_hot_slide import slide, on_slide, P0, P1, GRD

SCRIPT = os.path.join(HERE, "films", "shorts", "S113_slide_lap.md")
PRE = "FS-P113"; SECTION = {3, 6, 10}
L = math.dist(P0, P1); DIR = ((P1[0] - P0[0]) / L, (P1[1] - P0[1]) / L); NRM = (DIR[1], -DIR[0])
AS, KS3 = 1.9, 1.5
SHOE = (40, 90, 200)


def at(f, off=0.0, along=0.0):
    p = on_slide(f)
    return (p[0] + NRM[0] * off + DIR[0] * along, p[1] + NRM[1] * off + DIR[1] * along)


def pair(c, t, f, stuck=None, fear=0.0, a=1.0, red=0.0):
    """Adult sitting on the slide at fraction f with the child on the lap. stuck = slide fraction where the child's
    shoe caught (the foot stays there)."""
    hp = at(f, 30)
    ft = at(f, 14, 230)
    figure(c, hp, AS, t, a, facing=1, lean=-18, feet=(ft, (ft[0] + 10, ft[1] + 6)), fear=fear, parts="back")
    kh = at(f, 70, 70)
    kf = at(f, 40, 175) if stuck is None else at(stuck, 10, 0)
    if stuck is not None and math.dist(kh, kf) > 110 * KS3 / 1.5:
        kf = (kh[0] + (kf[0] - kh[0]) * 0.9, kh[1] + (kf[1] - kh[1]) * 0.9)
    r = kid(c, kh, KS3, t, a, lean=-14, feet=(kf, (kh[0] + 70 * DIR[0] + 10, kh[1] + 70 * DIR[1])), fear=fear, gaze=0.5,
            hands=((kh[0] + 30, kh[1] - 40), (kh[0] + 40, kh[1] - 30)))
    fill(c, circle(kf[0] + 4, kf[1] - 2, 15), SHOE, a)
    figure(c, hp, AS, t, a, facing=1, lean=-18, feet=(ft, (ft[0] + 10, ft[1] + 6)), parts="front",
           hands=(None, (kh[0] + 20, kh[1] - 50)))
    if red > 0: glow_blob(c, (kh[0] + kf[0]) / 2, (kh[1] + kf[1]) / 2, 110, RED, 0.7 * red)
    return kh, kf


def solo(c, t, f, fear=0.0, a=1.0):
    h = at(f, 20)
    ft = at(f, 10, 110)
    return kid(c, h, KS3, t, a, lean=-10, feet=(ft, (ft[0] + 14, ft[1] + 6)), hands=((h[0] - 40, h[1] - 10), (h[0] + 30, h[1] - 10)), fear=fear, gaze=0.5)


def bone(c, x0, y0, x1, y1, crack=0.0, a=1.0):
    stroke(c, line((x0, y0), (x1, y1)), (230, 230, 220), 46, a, glow=0.4)
    for x, y in ((x0, y0), (x1, y1)): fill(c, circle(x, y, 40), (230, 230, 220), a)
    if crack > 0:
        mx, my = (x0 + x1) / 2, (y0 + y1) / 2
        p = skia.Path(); p.moveTo(mx - 40, my - 10); p.lineTo(mx - 10, my + 14); p.lineTo(mx + 10, my - 12); p.lineTo(mx + 40, my + 10)
        stroke(c, p, RED, 8, crack * a, glow=1.0)


def shot(c, i, u, d, t):
    C = lambda s, *a, **k: caption(c, u, d, s, *a, **k)
    c.save()
    if i == 0:                                   # you went down the slide with your son on your lap to protect him
        cam(c, 1.0, CX, 1150, t=t); slide(c, t)
        pair(c, t, lerp(0.05, 0.25, smooth(seg(u, 0.2 * d, d))))
        glow_blob(c, 500, 1020, 200, YEL, 0.15)
    elif i == 1:                                 # and halfway down, his leg twisted under you
        k = seg(u, 0.0, 0.6 * d)
        cam(c, 1.0, CX, 1150, t=t); slide(c, t)
        st = 0.45
        f = lerp(0.25, 0.5, smooth(k))
        pair(c, t, f, stuck=st if f > 0.32 else None, fear=seg(u, 0.4 * d, 0.6 * d), red=seg(u, 0.45 * d, 0.65 * d))
    elif i == 2:                                 # your son's shoe stuck to the side of the slide
        p_ = at(0.5, 0, 120); cam(c, 1.35, p_[0], p_[1] - 220, t=t); slide(c, t)
        pair(c, t, 0.5, stuck=0.68)
        p = at(0.68, 10, 0)
        stroke(c, circle(p[0], p[1], 40), YEL, 4, seg(u, 0.2 * d, 0.4 * d), glow=1.0)
        for j in range(3): stroke(c, line((p[0] + 20 + 12 * j, p[1] + 12 + 8 * j), (p[0] + 60 + 12 * j, p[1] + 40 + 8 * j)), YEL, 3, seg(u, 0.2 * d, 0.4 * d), glow=0.8)
    elif i == 3:                                 # but you're heavier, and your body is still sliding fast
        cam(c, 1.0, CX, 1150, t=t); slide(c, t)
        pair(c, t, 0.4, stuck=0.5)
        k = seg(u, 0.1 * d, 0.4 * d)
        a0 = at(0.4, 330, 0)
        arrow(c, a0[0], a0[1], a0[0] + 300 * DIR[0] * k, a0[1] + 300 * DIR[1] * k, RED, 22, k, head=50)
        label(c, "أتقل", a0[0] - 70, a0[1] - 60, 70, RED, seg(u, 0.3 * d, 0.5 * d))
        p = at(0.5, 10, 0); stroke(c, circle(p[0], p[1], 34), YEL, 5, 1.0, glow=1.0)
    elif i == 4:                                 # so all your weight twists his small leg
        cam(c, 1.0, CX, 1150, t=t); dark(c)
        k = seg(u, 0.1 * d, 0.6 * d)
        cx, cy = CX, 1250
        bone(c, cx - 330, cy - 300, cx + 90, cy + 90, crack=seg(u, 0.5 * d, 0.65 * d))
        fill(c, circle(cx + 150, cy + 150, 70), SHOE, 1.0)
        stroke(c, circle(cx + 150, cy + 150, 90), YEL, 5, 1.0, glow=0.9)
        p = skia.Path(); p.addArc(skia.Rect.MakeLTRB(cx - 400, cy - 450, cx + 200, cy + 150), 190, 100 * k)
        stroke(c, p, RED, 14, 1.0, glow=1.0)
        arrow(c, 120, 700, 120 + 300 * k, 700 + 260 * k, RED, 24, k, head=56)
    elif i == 5:                                 # and pediatricians found many fractures happen this way
        cam(c, 1.0, CX, 1150, t=t); dark(c); floor(c, FL)
        bd = skia.Path(); bd.addRoundRect(skia.Rect.MakeLTRB(470, 760, 1000, 1360), 20, 20); fill(c, bd, (20, 30, 50), 1.0); stroke(c, bd, CYAN, 6, 1.0, glow=0.7)
        bone(c, 640, 860, 830, 1260, crack=0.6 + 0.4 * math.sin(t * 4) ** 2)
        man(c, 260, t, facing=1, hands=((470, 1060), None), gaze=0.6)
    elif i == 6:                                 # one: your son goes down the slide alone
        cam(c, 1.0, CX, 1150, t=t); slide(c, t)
        solo(c, t, lerp(0.1, 0.7, smooth(seg(u, 0.1 * d, d))))
        check(c, 300, 1700, 55, seg(u, 0.6 * d, 0.8 * d))
    elif i == 7:                                 # two: if you worry, stand beside him, not under him
        cam(c, 1.0, CX, 1150, t=t); slide(c, t)
        f = lerp(0.3, 0.75, smooth(seg(u, 0.1 * d, d)))
        h_ = at(f, 20)
        man(c, h_[0] + 190, t, y=GRD, facing=-1, hands=((h_[0] + 40, h_[1] - 40), None), gaze=-0.5)
        solo(c, t, f)
        check(c, 300, 1700, 55, seg(u, 0.6 * d, 0.8 * d))
    elif i == 8:                                 # three: pick a slide his size
        cam(c, 1.0, CX, 1150, t=t); dark(c); sky(c, t, 0.6); floor(c, GRD)
        q0, q1 = (360, 1220), (760, 1450)
        stroke(c, line((q0[0] - 20, q0[1]), (q0[0] - 20, GRD)), WHITE, 8, 1.0, glow=0.3)
        stroke(c, line((q0[0] - 100, q0[1]), (q0[0] - 100, GRD)), WHITE, 8, 1.0, glow=0.3)
        stroke(c, line(q0, q1), GREEN, 22, 1.0, glow=0.7); stroke(c, line(q1, (q1[0] + 80, q1[1] + 6)), GREEN, 22, 1.0, glow=0.7)
        kid(c, (q0[0] + 30, q0[1] - 20), KS3, t, lean=-10, feet=((q0[0] + 130, q0[1] + 40), (q0[0] + 140, q0[1] + 46)), gaze=0.5)
        check(c, 860, 1100, 55, seg(u, 0.6 * d, 0.8 * d))
    elif i == 9:                                 # your hug on the way down... is not safety
        z = lerp(1.0, 1.4, smooth(seg(u, 0.0, d)))
        cam(c, z, *at(0.35, 60, 80), t=t); slide(c, t)
        pair(c, t, 0.35, stuck=0.45, red=0.5 + 0.3 * math.sin(t * 4))
    else:
        outro(c, u, d, i, t, teaser="بكره: خطر جديد")
    c.restore()

    if i == 0: C("نزلت الزحليقة وابنك على رجلك", -1.0, px=84)
    elif i == 1: C("في النص، رجله اتلوت تحتك", 0.0, color=RED, px=90)
    elif i == 2: C("جزمة ابنك لزقت في جنب الزحليقة", 0.0, color=YEL, px=80)
    elif i == 3: C("انت أتقل، وجسمك لسه نازل", 0.0, color=RED, px=88)
    elif i == 4: C("وزنك كله بيلوي رجله الصغيرة", 0.0, color=RED, px=84)
    elif i == 5: C("كسور كتير بتحصل بالشكل ده", 0.0, color=CYAN, px=86)
    elif i == 6: step(c, u, 1); C("ابنك ينزل الزحليقة لوحده", 0.3, color=GREEN, px=88)
    elif i == 7: step(c, u, 2); C("اقف جنبه، مش تحته", 0.3, color=GREEN, px=96)
    elif i == 8: step(c, u, 3); C("اختار زحليقة على قده", 0.3, color=GREEN, px=94)
    elif i == 9: C("حضنك وانتو نازلين… مش أمان", 0.0, color=RED, px=86)


def cfg():
    return cfg_default("tense", sfx=[(when(1, 0.5), "drop", 0.10)])


if __name__ == "__main__":
    run(sys.argv, shot, SCRIPT, PRE, SECTION, tag="s113", cfg=cfg)
