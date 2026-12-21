# -*- coding: utf-8 -*-
"""Physics of Danger daily short J101: a metal slide in the midday sun. Metal in the sun absorbs heat all day and
can pass 60 degrees C, hotter than a cup of tea; metal conducts heat into skin much faster than wood or plastic, and a
child's thin skin burns in seconds. Touch it with the back of your hand first, pick shaded equipment or wait for the
afternoon, clothes and shoes on (US CPSC playground burn warning).
    python fisabil/cine/shorts/s101_hot_slide.py sheet - OUT.png [a b] | render VO_DIR OUT.mp4
"""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from apr_kit import *                                      # noqa: F401,F403
from s39_balcony import kid

SCRIPT = os.path.join(HERE, "films", "shorts", "S101_hot_slide.md")
PRE = "FS-P101"; SECTION = {3, 6, 10}
P0, P1 = (330, 930), (900, 1430); KS2 = 1.8; GRD = 1500


def on_slide(f):
    return (lerp(P0[0], P1[0], f), lerp(P0[1], P1[1], f))


def slide(c, t, hot=0.0, a=1.0, shade=0.0):
    dark(c); sky(c, t, 0.6); floor(c, GRD)
    stroke(c, line((P0[0] - 20, P0[1]), (P0[0] - 20, GRD)), WHITE, 8, a, glow=0.3)
    stroke(c, line((P0[0] - 120, P0[1]), (P0[0] - 120, GRD)), WHITE, 8, a, glow=0.3)
    for j in range(6):
        y = P0[1] + (GRD - P0[1]) * (j + 0.5) / 6; stroke(c, line((P0[0] - 120, y), (P0[0] - 20, y)), WHITE, 6, a, glow=0)
    stroke(c, line((P0[0] - 140, P0[1]), (P0[0], P0[1])), WHITE, 10, a, glow=0.3)
    colr = tuple(int(lerp(v, w, hot)) for v, w in zip((180, 190, 210), (255, 120, 40)))
    stroke(c, line(P0, P1), colr, 22, a, glow=0.6 + 1.2 * hot)
    stroke(c, line(P1, (P1[0] + 120, P1[1] + 10)), colr, 22, a, glow=0.6 + 1.2 * hot)
    stroke(c, line((P1[0] + 100, P1[1] + 10), (P1[0] + 100, GRD)), WHITE, 8, a, glow=0.3)
    if hot > 0: heat_waves(c, P0[0] + 60, P1[0], P1[1] - 200, t, hot * a, ORANGE, 6)
    if shade > 0:
        tr = skia.Path(); tr.addOval(skia.Rect.MakeLTRB(120, 600, 900, 850)); fill(c, tr, (30, 70, 40), shade); stroke(c, tr, GREEN, 6, shade, glow=0.5)
        stroke(c, line((780, 830), (780, GRD)), (120, 90, 60), 26, shade, glow=0)
        sh = skia.Path(); sh.moveTo(120, 850); sh.lineTo(900, 850); sh.lineTo(900, GRD); sh.lineTo(120, GRD); sh.close(); fill(c, sh, (0, 0, 0), 0.25 * shade)


def sitter(c, t, f, fear=0.0, a=1.0, hot_legs=0.0, shoes=False):
    h = on_slide(f); h = (h[0], h[1] - 18)
    ft = (h[0] + 80, h[1] + 70)
    kid(c, h, KS2, t, a, lean=-10, feet=(ft, (ft[0] + 14, ft[1] + 6)), hands=((h[0] - 40, h[1] - 10), (h[0] + 30, h[1] - 10)), fear=fear, gaze=0.5)
    if hot_legs > 0: glow_blob(c, h[0] + 40, h[1] + 40, 110, RED, 0.6 * hot_legs)
    if shoes:
        for dx in (0, 14): fill(c, circle(ft[0] + dx + 4, ft[1] - 2, 15), (40, 90, 200), a)
    return h


def shot(c, i, u, d, t):
    C = lambda s, *a, **k: caption(c, u, d, s, *a, **k)
    c.save()
    if i == 0:                                   # your child sat on a metal slide at the hottest time of noon
        cam(c, 1.0, CX, 1150, t=t); slide(c, t, hot=0.7); sun(c, 600, 720, 70, 1.0, t)
        sitter(c, t, 0.04)
    elif i == 1:                                 # and his legs got burned before he reached the bottom
        k = seg(u, 0.05 * d, 0.9 * d)
        cam(c, 1.0, CX, 1150, t=t); slide(c, t, hot=0.8); sun(c, 600, 720, 70, 1.0, t)
        sitter(c, t, lerp(0.04, 0.7, ein(k)), fear=seg(k, 0.3, 0.7), hot_legs=seg(k, 0.2, 0.6))
    elif i == 2:                                 # metal in the sun soaks up heat all day
        k = seg(u, 0.0, d)
        cam(c, 1.0, CX, 1150, t=t); slide(c, t, hot=k); sun(c, 600, 720, 70, 1.0, t)
        for j in range(4):
            ph = (t * 0.8 + j / 4) % 1.0
            sx, sy = 600, 720; ex, ey = on_slide(0.2 + 0.2 * j)
            arrow(c, lerp(sx, ex, ph * 0.6) - 40, lerp(sy, ey, ph * 0.6), lerp(sx, ex, ph * 0.6 + 0.3) - 40, lerp(sy, ey, ph * 0.6 + 0.3), YEL, 6, 0.8, head=20)
    elif i == 3:                                 # it can pass 60 degrees, hotter than a cup of tea
        cam(c, 1.0, CX, 1150, t=t); dark(c); floor(c, FL)
        k = smooth(seg(u, 0.05 * d, 0.5 * d))
        x = 300
        stroke(c, line((x, FL - 100), (x, FL - 700)), WHITE, 30, 1.0, glow=0.3)
        stroke(c, line((x, FL - 100), (x, FL - 100 - 560 * k)), RED, 16, 1.0, glow=0.9); fill(c, circle(x, FL - 80, 40), RED, 1.0)
        label(c, "٦٠ درجة", x, FL - 780, 74, RED, seg(u, 0.3 * d, 0.5 * d))
        cup = skia.Path(); cup.moveTo(620, FL - 260); cup.lineTo(860, FL - 260); cup.lineTo(830, FL - 20); cup.lineTo(650, FL - 20); cup.close()
        fill(c, cup, (60, 40, 30), 1.0); stroke(c, cup, WHITE, 6, 1.0, glow=0.4)
        hd = skia.Path(); hd.addArc(skia.Rect.MakeLTRB(820, FL - 220, 920, FL - 100), -90, 180); stroke(c, hd, WHITE, 8, 1.0)
        puff(c, 740, FL - 280, t, 0.8, n=6, spread=80, rise=240, sz=0.8)
    elif i == 4:                                 # metal passes heat to your skin fast, faster than wood and plastic
        cam(c, 1.0, CX, 1150, t=t); dark(c)
        k = smooth(seg(u, 0.1 * d, 0.7 * d))
        for j, (nm, fr, colr) in enumerate((("الحديد", 1.0, RED), ("الخشب", 0.18, ORANGE), ("البلاستيك", 0.12, YEL))):
            y = 820 + 300 * j
            label(c, nm, 860, y - 30, 64, colr, 1.0)
            bar(c, 120, y + 20, 820, 56, fr * k, colr, 1.0)
    elif i == 5:                                 # and a child's skin is thin, so it burns in seconds
        cam(c, 1.2, 640, 1250, t=t); slide(c, t, hot=1.0)
        h = sitter(c, t, 0.72, fear=1.0, hot_legs=1.0)
        ring(c, 470, 1420, 90, seg(u, 0.05 * d, 0.6 * d), "ثواني", RED, 1.0, px=44)
    elif i == 6:                                 # one: touch the slide with the back of your hand first
        k = smooth(seg(u, 0.1 * d, 0.5 * d))
        cam(c, 1.0, CX, 1150, t=t); slide(c, t, hot=0.6); sun(c, 600, 720, 70, 1.0, t)
        p = on_slide(0.75)
        man(c, 940, t, y=GRD, s=1.7, facing=-1, hands=(None, mix((960, GRD - 250), (p[0] + 10, p[1] - 14), k)), gaze=-0.6)
        if k > 0.95: glow_blob(c, p[0], p[1], 70, ORANGE, 0.5)
        check(c, 860, 820, 45, seg(u, 0.6 * d, 0.8 * d))
    elif i == 7:                                 # two: pick the play things in the shade, or wait for the afternoon
        cam(c, 1.0, CX, 1150, t=t); slide(c, t, hot=0.0, shade=smooth(seg(u, 0.05 * d, 0.4 * d)))
        sitter(c, t, 0.3)
        label(c, "الضل", 560, 735, 72, GREEN, seg(u, 0.3 * d, 0.5 * d))
        check(c, 860, 1000, 45, seg(u, 0.65 * d, 0.85 * d))
    elif i == 8:                                 # three: clothes, and feet in shoes, not barefoot
        cam(c, 1.35, 560, 1260, t=t); slide(c, t, hot=0.3)
        sitter(c, t, 0.35, shoes=True)
        check(c, 860, 900, 45, seg(u, 0.5 * d, 0.7 * d))
    elif i == 9:                                 # a toy in the sun... can turn into a frying pan
        cam(c, lerp(1.0, 1.2, smooth(seg(u, 0.0, d))), CX, 1150, t=t); slide(c, t, hot=1.0); sun(c, 600, 720, 85, 1.0, t)
        glow_blob(c, CX, 1180, 420, ORANGE, 0.2 + 0.1 * math.sin(t * 4))
    else:
        outro(c, u, d, i, t, teaser="بكره: خطر جديد")
    c.restore()

    if i == 0: C("زحليقة حديد في عز الضهر", -1.0, px=90)
    elif i == 1: C("ورجله اتحرقت قبل ما يوصل", 0.0, color=RED, px=86)
    elif i == 2: C("بيمتص الحرارة طول اليوم", 0.0, color=YEL, px=88)
    elif i == 3: C("أسخن من كوباية شاي", 0.0, color=RED, px=96)
    elif i == 4: C("الحديد بينقل الحرارة بسرعة", 0.0, color=YEL, px=86)
    elif i == 5: C("جلد الطفل بيتحرق في ثواني", 0.0, color=RED, px=86)
    elif i == 6: step(c, u, 1); C("المس بضهر إيدك الأول", 0.3, color=GREEN, px=92)
    elif i == 7: step(c, u, 2); C("اللعب اللي في الضل", 0.3, color=GREEN, px=96)
    elif i == 8: step(c, u, 3); C("هدوم… ورجلين في جزمة", 0.3, color=GREEN, px=94)
    elif i == 9: C("لعبة في الشمس… ممكن تبقى طاسة", 0.0, color=RED, px=80)


def cfg():
    return cfg_default("tense", sfx=[(when(1, 0.6), "whoosh", 0.06)])


if __name__ == "__main__":
    run(sys.argv, shot, SCRIPT, PRE, SECTION, tag="s101", cfg=cfg)
