# -*- coding: utf-8 -*-
"""Physics of Danger daily short J20: a swallowed button battery burns the throat within hours. Emergency now.
    python fisabil/cine/shorts/s20_battery.py sheet - OUT.png [a b] | render - OUT.mp4 | render VO_DIR OUT.mp4
"""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from neon_short import *                                   # noqa: F401,F403
import numpy as np

SCRIPT = os.path.join(HERE, "films", "shorts", "S20_button_battery.md")
PRE = "FS-P020"; SECTION = {3, 6, 10}
KS = 1.05                                                  # the child
SIL = (200, 205, 215); OH = (190, 120, 255)
_R = np.random.default_rng(20).random((60, 4))


def coin(c, x, y, r, a=1.0, face=True, glow_=0.6):
    if face:
        stroke(c, circle(x, y, r), SIL, 5, a, glow=glow_); stroke(c, circle(x, y, r * 0.75), SIL, 3, 0.6 * a, glow=0)
        text(c, "+", x, y + 2, r * 1.0, SIL, a, maxw=r * 1.4)
    else:
        b = skia.Path(); b.addRoundRect(skia.Rect.MakeLTRB(x - r, y - r * 0.25, x + r, y + r * 0.25), 6, 6); fill(c, b, (40, 42, 50), a); stroke(c, b, SIL, 5, a, glow=glow_)

def remote(c, x, y, s, a=1.0, ang=0.0, cover=1.0, tape=0.0):
    c.save(); c.translate(x, y); c.rotate(ang); c.scale(s, s)
    b = skia.Path(); b.addRoundRect(skia.Rect.MakeLTRB(-60, -200, 60, 200), 30, 30); fill(c, b, (22, 24, 30), a); stroke(c, b, WHITE, 6, a)
    c.drawCircle(0, -150, 16, skia.Paint(AntiAlias=True, Color=col(RED, a)))
    for j in range(6): c.drawCircle(-25 + 50 * (j % 2), -80 + 45 * (j // 2), 12, skia.Paint(AntiAlias=True, Color=col(DIM, a)))
    cv = skia.Path(); cv.addRoundRect(skia.Rect.MakeLTRB(-46, 90, 46, 180), 10, 10)
    if cover > 0:
        c.save(); c.translate(80 * (1 - cover), 0); stroke(c, cv, WHITE, 4, a * (0.4 + 0.6 * cover)); c.restore()
    else:
        stroke(c, cv, DIM, 3, a, dash=(10, 8))
    if tape > 0:
        tp = skia.Path(); tp.addRect(skia.Rect.MakeLTRB(-75, 110, -75 + 150 * tape, 160)); fill(c, tp, YEL, 0.35 * a); stroke(c, tp, YEL, 4, a, glow=0.8)
    c.restore()

def kid_sit(c, x, t, hands=(None, None), a=1.0, f=1, **kw):
    hp = (x, FL - 26 * KS)
    figure(c, hp, KS, t, a, facing=f, lean=-4, gaze=0.5 * f, arm_len=44, leg_len=30, knee=(1, 1),
           feet=((x + 110 * KS * f, FL), (x + 100 * KS * f, FL - 4)), hands=hands, **kw)
    return hp

def profile(c, x, y, s, a=1.0):
    """Big side silhouette of a child's head and neck with the food pipe (oesophagus) drawn inside."""
    hd = skia.Path(); hd.addCircle(x, y, 260 * s); fill(c, hd, (26, 28, 36), a); stroke(c, hd, WHITE, 7, a)
    nk = skia.Path(); nk.addRect(skia.Rect.MakeLTRB(x - 120 * s, y + 200 * s, x + 110 * s, y + 760 * s)); fill(c, nk, (26, 28, 36), a)
    stroke(c, line((x - 120 * s, y + 230 * s), (x - 120 * s, y + 760 * s)), WHITE, 7, a); stroke(c, line((x + 110 * s, y + 230 * s), (x + 110 * s, y + 760 * s)), WHITE, 7, a)
    c.drawCircle(x + 120 * s, y - 40 * s, 22 * s, skia.Paint(AntiAlias=True, Color=col(WHITE, a)))
    tube = skia.Path(); tube.moveTo(x + 150 * s, y + 90 * s); tube.cubicTo(x + 40 * s, y + 130 * s, x - 30 * s, y + 220 * s, x - 30 * s, y + 380 * s); tube.lineTo(x - 30 * s, y + 760 * s)
    stroke(c, tube, (255, 150, 160), 46 * s, 0.35 * a, glow=0, core=False); stroke(c, tube, (255, 150, 160), 5, a, glow=0.6)
    return (x - 30 * s, y + 420 * s)

def clock(c, x, y, r, frac, a=1.0, color=RED):
    stroke(c, circle(x, y, r), WHITE, 6, a)
    p = skia.Path(); p.moveTo(x, y); p.arcTo(skia.Rect.MakeLTRB(x - r + 10, y - r + 10, x + r - 10, y + r - 10), -90, 360 * frac, False); p.close()
    fill(c, p, color, 0.35 * a)
    an = math.radians(-90 + 360 * frac); stroke(c, line((x, y), (x + 0.8 * r * math.cos(an), y + 0.8 * r * math.sin(an))), color, 8, a, glow=1.0)


def shot(c, i, u, d, t):
    C = lambda s, *a, **k: caption(c, u, d, s, *a, **k)
    c.save()
    if i == 0:                                   # the child opens the remote; the little battery disappears (into the mouth)
        k = smooth(seg(u, 0.1 * d, 0.45 * d)); m = smooth(seg(u, 0.55 * d, 0.85 * d))
        cam(c, 2.0, 560, 1260, t=t); dark(c); floor(c, FL)
        hp = kid_sit(c, 470, t, hands=(at(470, 1, 80, -40, y=FL + 34 * KS, s=KS), mix((620, FL - 120), point(hp_ := (470, FL - 26 * KS), KS, 1, -4, *MOUTH), m)))
        remote(c, 640, FL - 60, 0.5, ang=80, cover=1 - k)
        if m < 0.95:
            bx, by = mix((640, FL - 30), point((470, FL - 26 * KS), KS, 1, -4, *MOUTH), m)
            coin(c, bx, by, 18 * (1 - 0.3 * m), seg(u, 0.25 * d, 0.4 * d))
    elif i == 1:                                 # plays on as if nothing happened; the parent doesn't know
        cam(c, 1.2, CX, 1000, t=t); dark(c); floor(c, FL)
        kid_sit(c, 380, t, hands=(at(380, 1, 90, 10, y=FL + 34 * KS, s=KS), at(380, 1, 100, -30 + 20 * math.sin(t * 4), y=FL + 34 * KS, s=KS)), eyes=1.0)
        for j in range(3):
            b = skia.Path(); b.addRect(skia.Rect.MakeLTRB(520 + 70 * j, FL - 60 - 60 * (j == 1), 580 + 70 * j, FL - 60 * (j == 1)))
            stroke(c, b, (ORANGE, CYAN, GREEN)[j], 5, 1.0, glow=0.8)
        man(c, 860, t, s=1.8, facing=-1, gaze=1.0, hands=(None, at(860, -1, 50, -150, s=1.8)))
        stroke(c, circle(380, FL - 270, 170), RED, 5, 0.5 + 0.5 * math.sin(t * 4), glow=1.0, dash=(20, 14))
    elif i == 2:                                 # inside the throat a burn has started
        cam(c, 1.0, CX, 960, t=t); dark(c)
        p = profile(c, 560, 760, 1.0)
        k = smooth(seg(u, 0.2 * d, 0.9 * d))
        glow_blob(c, p[0], p[1], 60 + 160 * k, RED, 0.3 + 0.4 * k)
        coin(c, p[0], p[1], 40, 1.0, face=False, glow_=1.0)
    elif i == 3:                                 # stuck in the throat it drives current through the moist lining
        cam(c, 1.0, CX, 960, t=t); dark(c)
        tb = skia.Path(); tb.addRect(skia.Rect.MakeLTRB(330, 600, 750, 1750)); fill(c, tb, (255, 150, 160), 0.16)
        for x in (330, 750): stroke(c, line((x, 600), (x, 1750)), (255, 150, 160), 8, 1.0, glow=0.8)
        b = skia.Path(); b.addRoundRect(skia.Rect.MakeLTRB(350, 1080, 730, 1220), 20, 20); fill(c, b, (40, 42, 50)); stroke(c, b, SIL, 6, 1.0, glow=1.0)
        text(c, "+", 540, 1060, 70, ORANGE, 1.0, maxw=80); text(c, "−", 540, 1270, 80, OH, 1.0, maxw=80)
        k = seg(u, 0.3 * d, 0.6 * d)
        for sg in (-1, 1):
            p = skia.Path(); p.moveTo(540 + sg * 120, 1070); p.cubicTo(540 + sg * 260, 1060, 540 + sg * 260, 1240, 540 + sg * 120, 1230)
            stroke(c, p, YEL, 7, k, glow=1.2, dash=(24, 20), phase=-t * 300)
    elif i == 4:                                 # at the negative pole it makes a caustic (hydroxide)
        cam(c, 1.0, CX, 960, t=t); dark(c)
        tb = skia.Path(); tb.addRect(skia.Rect.MakeLTRB(330, 600, 750, 1750)); fill(c, tb, (255, 150, 160), 0.16)
        k = smooth(seg(u, 0.2 * d, 0.95 * d))
        for x in (330, 750): stroke(c, line((x, 600), (x, 1750)), (255, 150, 160), 8, 1.0, glow=0.8)
        burn = skia.Path(); burn.addOval(skia.Rect.MakeLTRB(540 - 220 - 60 * k, 1210, 540 + 220 + 60 * k, 1300 + 260 * k)); fill(c, burn, RED, 0.35 * k); stroke(c, burn, RED, 5, k, glow=1.2)
        b = skia.Path(); b.addRoundRect(skia.Rect.MakeLTRB(350, 1080, 730, 1220), 20, 20); fill(c, b, (40, 42, 50)); stroke(c, b, SIL, 6, 1.0, glow=1.0)
        for j in range(9):
            q = _R[j]; ph = (t * 0.6 + q[0]) % 1.0
            x = 400 + 280 * q[1]; y = 1260 + 260 * ph * k
            stroke(c, circle(x, y, 30), OH, 4, k * (1 - ph), glow=0.9); text(c, "OH", x, y + 2, 24, OH, k * (1 - ph), maxw=50)
    elif i == 5:                                 # two hours can burn through
        cam(c, 1.0, CX, 960, t=t); dark(c)
        k = smooth(seg(u, 0.1 * d, 0.9 * d))
        clock(c, 330, 1100, 200, k)
        tx(c, ar_num(round(2 * k * 60)) + " دقيقة", 330, 1400, 60, RED, 1.0, 1, maxw=360)
        for j in range(3): stroke(c, line((620 + 90 * j, 800), (620 + 90 * j, 1500)), (255, 150, 160), 30, 0.25, glow=0, core=False)
        c.drawRect(skia.Rect.MakeLTRB(590, 800, 590 + 240 * k, 1500), skia.Paint(Color=col(RED, 0.4)))
        stroke(c, line((590 + 240 * k, 800), (590 + 240 * k, 1500)), RED, 6, 1.0, glow=1.2)
        text(c, "جدار الزور", 740, 1580, 46, WHITE, 1.0, maxw=360)
    elif i == 6:                                 # one: to emergency now, even with no symptoms
        k = smooth(seg(u, 0.05 * d, 0.9 * d))
        cam(c, 1.2, CX, 1000, t=t); dark(c); sky(c, t, 0.5); floor(c, FL)
        hospital(c, 640)
        x = lerp(80, 470, k)
        man(c, x, t, s=1.8, facing=1, walk=1.3 * (k < 1), lean=10, hands=(at(x, 1, 50, -110, s=1.8, lean=10), at(x, 1, 60, -100, s=1.8, lean=10)))
        figure(c, at(x, 1, 50, -40, s=1.8, lean=10), 0.7, t, 1.0, facing=-1, lean=-60, arm_len=40, leg_len=26)
    elif i == 7:                                 # two: don't make him vomit; bring the battery packet
        w = 0.45 * d
        cam(c, 1.6 if u < w else 1.0, 600 if u < w else CX, 1300 if u < w else 960, t=t); dark(c)
        if u < w:
            floor(c, FL)
            kid_sit(c, 520, t, hands=(None, None))
            xmark(c, 720, 1250, 90, seg(u, 0.1 * d, 0.3 * d), 1.0, w=14)
            text(c, "ما يرجّعش", 720, 1380, 50, RED, 1.0, maxw=400)
        else:
            v = smooth(seg(u, w, w + 0.5))
            pk = skia.Path(); pk.addRoundRect(skia.Rect.MakeLTRB(330, 900, 750, 1380), 20, 20); fill(c, pk, (24, 26, 32)); stroke(c, pk, CYAN, 6, v, glow=0.8)
            for j in range(4): coin(c, 420 + 80 * j, 1050, 32, v)
            text(c, "CR2032", 540, 1250, 70, WHITE, v, maxw=380)
            forearm(c, (1100, 1500), (760, 1160), 1.4)
            check(c, 820, 900, 70, seg(u, w + 0.4, w + 0.8))
    elif i == 8:                                 # three: tape the battery covers shut
        k = smooth(seg(u, 0.15 * d, 0.75 * d))
        cam(c, 1.0, CX, 960, t=t); dark(c)
        remote(c, 540, 1050, 2.2, cover=1.0, tape=k)
        forearm(c, (1100, 1700), (540 - 165 + 330 * k + 40, 1050 + 2.2 * 135), 1.3)
        check(c, 860, 1500, 70, seg(u, 0.8 * d, d))
    elif i == 9:                                 # keep small batteries up high, out of reach
        cam(c, 1.2, CX, 1060, t=t); dark(c); floor(c, FL)
        stroke(c, line((520, 760), (980, 760)), WHITE, 7, 1.0)
        b = skia.Path(); b.addRoundRect(skia.Rect.MakeLTRB(640, 640, 860, 760), 12, 12); stroke(c, b, CYAN, 5, 1.0, glow=0.8)
        for j in range(3): coin(c, 690 + 60 * j, 700, 20)
        x = 540
        figure(c, (x, FL - LEG * KS), KS, t, 1.0, facing=1, gaze=1.0, arm_len=46, hands=(None, (x + 90, FL - 360 - 20 * math.sin(t * 3))))
        stroke(c, line((x + 100, FL - 400), (x + 100, 780)), GREEN, 4, 0.8, glow=0.8, dash=(14, 10))
        check(c, 920, 620, 60, seg(u, 0.5 * d, 0.8 * d))
    else:
        outro(c, u, d, i, t, teaser="بكره: خطر جديد")
    c.restore()

    if i == 0: C("البطارية الصغيرة اختفت", -1.0, px=96)
    elif i == 1: C("ولا كأن حاجة حصلت", 0.0, color=YEL, px=100)
    elif i == 2: C("جوه زوره… حرق بدأ", 0.0, color=RED, px=100)
    elif i == 3: C("بتعدي كهربا في الرطوبة", 0.0, color=YEL, px=92)
    elif i == 4: C("مادة كاوية عند السالب", 0.0, color=OH, px=94)
    elif i == 5: C("في ساعتين", 0.0, color=RED, px=120)
    elif i == 6: step(c, u, 1); C("الطوارئ فورا", 0.3, color=GREEN, px=110)
    elif i == 7: step(c, u, 2); C("ما يرجّعش… وخد العلبة", 0.3, color=GREEN, px=92)
    elif i == 8: step(c, u, 3); C("غطا البطارية بشريط", 0.3, color=GREEN, px=96)
    elif i == 9: C("البطاريات فوق… بعيد عن إيده", 0.3, color=WHITE, px=84)


def cfg():
    return cfg_default("tense", sfx=[(when(0, 0.85), "drop", 0.10), (when(2, 0.3), "rise", 0.10), (when(3, 0.3), "crackle", 0.06),
                                      (when(5, 0.1), "tick", 0.08), (when(5, 0.35), "tick", 0.08), (when(5, 0.6), "tick", 0.08),
                                      (when(5, 0.85), "tick", 0.08), (when(6, 0.1), "alarm", 0.06)])


if __name__ == "__main__":
    run(sys.argv, shot, SCRIPT, PRE, SECTION, tag="s20", cfg=cfg)
