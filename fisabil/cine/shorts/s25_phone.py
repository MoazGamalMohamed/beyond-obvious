# -*- coding: utf-8 -*-
"""Physics of Danger daily short J25: a phone charging under the pillow. Trapped heat, thermal runaway, fire.
    python fisabil/cine/shorts/s25_phone.py sheet - OUT.png [a b] | render - OUT.mp4 | render VO_DIR OUT.mp4
"""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from neon_short import *                                   # noqa: F401,F403
import numpy as np
from neon_j04 import fire
from s23_heater import room as broom, sleeper, zzz

SCRIPT = os.path.join(HERE, "films", "shorts", "S25_phone_pillow.md")
PRE = "FS-P025"; SECTION = {3, 6, 10}
HEAT = (255, 140, 60)
PIL = (450, 630, FL - 236, FL - 172)                        # pillow box
_R = np.random.default_rng(25).random((60, 4))


def phone_(c, x, y, s, t, a=1.0, heat=0.0, swell=0.0, charging=True, ang=0.0):
    c.save(); c.translate(x, y); c.rotate(ang); c.scale(s, s)
    b = skia.Path(); b.addRoundRect(skia.Rect.MakeLTRB(-80 - 10 * swell, -150, 80 + 10 * swell, 150), 22, 22)
    fill(c, b, (int(lerp(22, 90, heat)), int(lerp(24, 30, heat)), int(lerp(30, 20, heat))), a); stroke(c, b, lerp_c(WHITE, RED, heat), 6, a, glow=0.5 + heat)
    if swell > 0:
        p = skia.Path(); p.moveTo(-80, -100); p.quadTo(-80 - 110 * swell, 0, -80, 100); stroke(c, p, RED, 5, a * swell, glow=1.0)
        p = skia.Path(); p.moveTo(80, -100); p.quadTo(80 + 110 * swell, 0, 80, 100); stroke(c, p, RED, 5, a * swell, glow=1.0)
    if charging:
        bo = skia.Path(); bo.moveTo(10, -50); bo.lineTo(-20, 10); bo.lineTo(5, 10); bo.lineTo(-10, 60); bo.lineTo(25, -5); bo.lineTo(0, -5); bo.close()
        fill(c, bo, GREEN if heat < 0.5 else YEL, 0.8 * a)
        stroke(c, line((0, 150), (0, 230)), WHITE, 6, a)
    c.restore()

def lerp_c(p, q, k): return tuple(int(lerp(p[j], q[j], clamp(k))) for j in range(3))

def pillow(c, a=1.0, burn=0.0, t=0.0):
    x0, x1, y0, y1 = PIL
    p = skia.Path(); p.addRoundRect(skia.Rect.MakeLTRB(x0, y0, x1, y1), 30, 30); fill(c, p, (34, 34, 42), a); stroke(c, p, lerp_c(DIM, ORANGE, burn), 6, a, glow=burn)

def waves(c, x, y, t, k, up=True, a=1.0, n=3, color=HEAT, spread=60):
    for j in range(n):
        ph = (t * 0.9 + j / n) % 1.0; xx = x + (j - (n - 1) / 2) * spread
        p = skia.Path(); p.moveTo(xx, y - 0 * ph)
        for m in range(1, 7): p.lineTo(xx + 14 * math.sin(m * 1.4 + t * 5), y - (40 * m) * (1 if up else -1) * (0.4 + ph))
        stroke(c, p, color, 5, k * a * math.sin(ph * math.pi), glow=1.0)

def smokewisp(c, x, y, t, k, a=1.0):
    for j in range(8):
        ph = (t * 0.4 + j / 8) % 1.0
        c.drawCircle(x + 40 * math.sin(j + t) + 60 * ph, y - 400 * ph, 30 + 60 * ph, skia.Paint(AntiAlias=True, Color=col((150, 150, 160), 0.3 * k * a * (1 - ph)), MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 20)))


def shot(c, i, u, d, t):
    C = lambda s, *a, **k: caption(c, u, d, s, *a, **k)
    c.save()
    if i == 0:                                   # asleep, the phone charging under the pillow
        k = smooth(seg(u, 0.1 * d, 0.6 * d))
        cam(c, lerp(1.5, 1.9, k), 440, 1190, t=t); broom(c, t, dim=0.2, window=False)
        phone_(c, 540, FL - 200, 0.28, t, ang=90)
        stroke(c, line((500, FL - 200), (420, FL - 140), (200, FL - 130)), WHITE, 4, 1.0)
        pillow(c, a=0.85)
        sleeper(c, t); zzz(c, 560, FL - 330, t)
        glow_blob(c, 540, FL - 205, 80, GREEN, 0.4 * (0.6 + 0.4 * math.sin(t * 3)))
    elif i == 1:                                 # two hours later: a burning smell
        k = seg(u, 0.0, 0.5 * d)
        cam(c, 1.5, 420, 1120, t=t); broom(c, t, dim=0.3, window=False)
        pillow(c, burn=0.4); sleeper(c, t, eyes=seg(u, 0.6 * d, 0.9 * d))
        glow_blob(c, 540, FL - 205, 120, ORANGE, 0.4)
        smokewisp(c, 540, FL - 240, t, seg(u, 0.3 * d, d))
        stroke(c, circle(200, 900, 110), WHITE, 5, 1.0); an = math.radians(-90 + 720 * k)
        stroke(c, line((200, 900), (200 + 80 * math.cos(an), 900 + 80 * math.sin(an))), YEL, 7, 1.0, glow=1.0)
        tx(c, "+٢ ساعة", 200, 1060, 54, YEL, 1.0, 1, maxw=300)
    elif i == 2:                                 # the pillow itself is on fire; he jolts up
        k = smooth(seg(u, 0.1 * d, 0.5 * d))
        cam(c, 1.3, 400, 1160, t=t, shake=4 * k); broom(c, t, dim=0.2, window=False)
        hp = (300, FL - 190)
        figure(c, hp, 1.4, t, 1.0, facing=1, lean=lerp(-88, -10, k), fear=k, arm_len=52, feet=((540, FL - 186), (530, FL - 180)), hands=((hp[0] + 80, hp[1] - 200 * k), (hp[0] + 100, hp[1] - 220 * k)), knee=(1, 1), leg_len=40)
        pillow(c, burn=1.0)
        fire(c, 540, FL - 230, 180, 240 * seg(u, 0.0, 0.4 * d) + 40, t)
        smokewisp(c, 540, FL - 400, t, 1.0)
    elif i == 3:                                 # charging, a phone gives off heat
        cam(c, 1.0, CX, 960, t=t); dark(c)
        phone_(c, CX, 1150, 1.6, t, heat=0.2)
        stroke(c, line((CX, 1150 + 240), (CX, 1800)), WHITE, 8, 1.0)
        waves(c, CX, 860, t, 1.0, n=4, spread=90)
        for sg in (-1, 1): waves(c, CX + sg * 220, 1100, t + 0.3, 0.7, n=1)
    elif i == 4:                                 # the pillow traps that heat around it
        k = seg(u, 0.05 * d, 0.95 * d)
        cam(c, 1.0, CX, 960, t=t); dark(c)
        phone_(c, CX, 1250, 1.1, t, heat=0.3 + 0.5 * k, ang=90)
        p = skia.Path(); p.addRoundRect(skia.Rect.MakeLTRB(160, 1000, 920, 1240), 80, 80); fill(c, p, (34, 34, 42), 0.85); stroke(c, p, DIM, 7, 1.0)
        for j in range(6):
            ph = (t * 0.8 + j / 6) % 1.0; x = 260 + 110 * j
            y = 1260 - 200 * (1 - abs(1 - 2 * ph))
            c.drawCircle(x, y, 10, skia.Paint(AntiAlias=True, Color=col(HEAT, 0.8)))
        glow_blob(c, CX, 1260, 260, RED, 0.4 * k)
        tb = skia.Path(); tb.addRoundRect(skia.Rect.MakeLTRB(950, 900, 1010, 1500), 30, 30); stroke(c, tb, WHITE, 5, 1.0)
        c.drawRect(skia.Rect.MakeLTRB(966, lerp(1400, 960, k), 994, 1490), skia.Paint(Color=col(lerp_c(YEL, RED, k))))
        tx(c, "°" + ar_num(round(lerp(35, 70, k))), 980, 840, 56, lerp_c(YEL, RED, k), 1.0, 1, maxw=200)
    elif i == 5:                                 # thermal runaway: it heats itself until it ignites
        cam(c, 1.0, CX, 960, t=t); dark(c)
        k = seg(u, 0.05 * d, 0.8 * d)
        for j in range(6):
            h = seg(k, j / 7, (j + 1.5) / 7)
            cx = 220 + 128 * j
            p = skia.Path(); p.addRoundRect(skia.Rect.MakeLTRB(cx - 50, 1000, cx + 50, 1400), 16, 16)
            fill(c, p, lerp_c((30, 34, 40), RED, h), 0.6); stroke(c, p, lerp_c(WHITE, RED, h), 6, 1.0, glow=0.5 + h)
            if 0.1 < h < 1 and j < 5: arrow(c, cx + 55, 1200, cx + 75, 1200, ORANGE, 6, 1.0, head=14)
        lp = skia.Path(); lp.addArc(skia.Rect.MakeLTRB(330, 640, 750, 960), 200, 300); stroke(c, lp, RED, 7, 0.8, glow=1.0, dash=(26, 16), phase=-t * 200)
        f = seg(u, 0.75 * d, d)
        if f > 0: fire(c, CX, 1000, 700, 520 * f, t)
    elif i == 6:                                 # one: charge on a hard, open surface like a table
        cam(c, 1.0, CX, 1000, t=t); dark(c); floor(c, FL)
        stroke(c, line((240, 1250), (840, 1250)), WHITE, 9, 1.0); [stroke(c, line((x, 1250), (x, FL)), WHITE, 7, 1.0) for x in (280, 800)]
        phone_(c, 540, 1215, 0.45, t, heat=0.1, ang=90)
        waves(c, 540, 1150, t, 1.0, n=3, spread=60, color=YEL)
        check(c, 840, 900, 70, seg(u, 0.5 * d, 0.8 * d))
    elif i == 7:                                 # two: never on the bed or under the pillow
        cam(c, 1.5, 420, 1200, t=t); broom(c, t, window=False)
        phone_(c, 540, FL - 200, 0.28, t, ang=90); pillow(c, a=0.85)
        xmark(c, 540, FL - 360, 120, seg(u, 0.2 * d, 0.5 * d), 1.0, w=14)
    elif i == 8:                                 # three: a proper charger, not just any
        cam(c, 1.0, CX, 960, t=t); dark(c)
        for j, ok in enumerate((True, False)):
            x = 320 + 440 * j
            b = skia.Path(); b.addRoundRect(skia.Rect.MakeLTRB(x - 110, 940, x + 110, 1200), 20, 20); fill(c, b, (26, 26, 32)); stroke(c, b, GREEN if ok else RED, 6, 1.0, glow=0.8)
            for sg in (-1, 1): stroke(c, line((x + sg * 40, 940), (x + sg * 40, 870)), WHITE, 10, 1.0)
            stroke(c, line((x, 1200), (x, 1420)), WHITE, 6, 1.0)
            if not ok:
                for m in range(4): stroke(c, line((x - 60 + 30 * m, 980), (x - 40 + 30 * m, 1060)), WHITE, 3, 0.8, glow=0.6)
                xmark(c, x, 1070, 80, seg(u, 0.4 * d, 0.6 * d), 1.0, w=12)
            else:
                check(c, x, 1070, 70, seg(u, 0.2 * d, 0.4 * d))
    elif i == 9:                                 # a swollen battery: stop using it
        k = smooth(seg(u, 0.1 * d, 0.5 * d))
        cam(c, 1.0, CX, 960, t=t); dark(c)
        phone_(c, CX, 1150, 1.5, t, swell=k, charging=False)
        xmark(c, CX, 1150, 200, seg(u, 0.6 * d, 0.8 * d), 1.0, w=18)
    else:
        outro(c, u, d, i, t, teaser="بكره: خطر جديد")
    c.restore()

    if i == 0: C("بيشحن تحت المخدة", -1.0, px=104)
    elif i == 1: C("بعد ساعتين… ريحة حريق", 0.0, color=ORANGE, px=92)
    elif i == 2: C("المخدة بقت ولعة", 0.0, color=RED, px=108)
    elif i == 3: C("الشحن بيطلع حرارة", 0.0, color=HEAT, px=100)
    elif i == 4: C("المخدة بتحبس الحرارة", 0.0, color=RED, px=96)
    elif i == 5: C("البطارية بتسخن نفسها… وتولع", 0.0, color=RED, px=82)
    elif i == 6: step(c, u, 1); C("اشحن على ترابيزة", 0.3, color=GREEN, px=100)
    elif i == 7: step(c, u, 2); C("مش على السرير", 0.3, color=RED, px=108)
    elif i == 8: step(c, u, 3); C("شاحن كويس", 0.3, color=GREEN, px=110)
    elif i == 9: C("بطارية منفوخة؟ بطّل", 0.3, color=RED, px=100)


def cfg():
    return cfg_default("urgent", sfx=[(when(1, 0.2), "tick", 0.08), (when(1, 0.5), "tick", 0.08), (when(2, 0.1), "crackle", 0.14),
                                       (when(2, 0.1), "boom", 0.08), (when(5, 0.75), "boom", 0.14), (when(5, 0.75), "crackle", 0.12), (when(9, 0.6), "click", 0.1)])


if __name__ == "__main__":
    run(sys.argv, shot, SCRIPT, PRE, SECTION, tag="s25", cfg=cfg)
