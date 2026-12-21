# -*- coding: utf-8 -*-
"""Physics of Danger daily short J100: a beach umbrella pulled out by the wind. The canopy is a large sail, the wind
drag on it grows with the square of the wind speed, and a pole that is not buried deep comes out at once; the
pointed steel tip then flies like a spear. Bury the pole about 60 cm, tilt the canopy into the wind, close it when
the wind picks up (US CPSC beach-umbrella injury warning).
    python fisabil/cine/shorts/s100_beach_umbrella.py sheet - OUT.png [a b] | render VO_DIR OUT.mp4
"""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from apr_kit import *                                      # noqa: F401,F403

SCRIPT = os.path.join(HERE, "films", "shorts", "S100_beach_umbrella.md")
PRE = "FS-P100"; SECTION = {3, 6, 10}
SND = 1380; SANDC = (110, 88, 54); EDGE = (230, 200, 140)
UX = 330


def shore(c, t, cut=False):
    dark(c); sky(c, t, 0.7)
    water(c, SND - 140, t, 0.7, amp=6, fa=0.25)
    p = skia.Path(); p.addRect(skia.Rect.MakeLTRB(-300, SND, 1400, 2300)); fill(c, p, SANDC, 1.0)
    stroke(c, line((-300, SND), (1400, SND)), EDGE, 5, 1.0, glow=0.4)
    if cut:
        for j in range(30):
            q = RND[j]; fill(c, circle(-200 + 1500 * q[0], SND + 30 + 700 * q[1], 3), (80, 64, 40), 1.0)


def umbrella(c, x, y, ang=0.0, open_k=1.0, a=1.0, depth=80, L=560, tip=True):
    """Pole foot (tip) at (x, y + depth) below the sand line; ang tilts the whole umbrella (degrees)."""
    c.save(); c.translate(x, y); c.rotate(ang)
    stroke(c, line((0, depth), (0, -L)), WHITE, 10, a, glow=0.4)
    if tip:
        tp = skia.Path(); tp.moveTo(-8, depth - 10); tp.lineTo(0, depth + 26); tp.lineTo(8, depth - 10); tp.close(); fill(c, tp, (200, 210, 230), a)
    w = 260 * (0.18 + 0.82 * open_k); h = lerp(260, 90, open_k)
    cp = skia.Path(); cp.moveTo(-w, -L + h); cp.quadTo(0, -L - 90 * open_k, w, -L + h); cp.lineTo(0, -L); cp.close()
    for j, colr in enumerate((RED, WHITE, RED, WHITE)):
        s0 = -w + 2 * w * j / 4; s1 = -w + 2 * w * (j + 1) / 4
        seg_ = skia.Path(); seg_.moveTo(0, -L - 10); seg_.lineTo(s0, -L + h - (0 if j in (0, 3) else 20)); seg_.lineTo(s1, -L + h - (0 if j in (0, 3) else 20)); seg_.close()
        fill(c, seg_, colr, 0.85 * a)
    stroke(c, cp, WHITE, 4, a, glow=0.5)
    c.restore()


def wind(c, t, a=1.0, n=9, y0=700, y1=1300, sp=1.0):
    for j in range(n):
        q = RND[70 + (j % 10)]; ph = (t * 1.6 * sp + q[0]) % 1.0
        y = lerp(y0, y1, j / max(1, n - 1)); x = lerp(-300, 1300, ph)
        p = skia.Path(); p.moveTo(x, y); p.quadTo(x + 90, y - 20, x + 180, y); p.quadTo(x + 230, y + 14, x + 210, y + 34)
        stroke(c, p, CYAN, 4, 0.55 * a * math.sin(math.pi * ph), glow=0.6)


def shot(c, i, u, d, t):
    C = lambda s, *a, **k: caption(c, u, d, s, *a, **k)
    c.save()
    if i == 0:                                   # the wind picked up on the beach, and the umbrella came out of the sand
        k = seg(u, 0.45 * d, d)
        cam(c, 1.0, CX, 1150, t=t); shore(c, t); wind(c, t, seg(u, 0.0, 0.3 * d), sp=1.4)
        lift = 160 * ein(k); x = UX + 260 * ein(k)
        umbrella(c, x, SND - lift, ang=lerp(0, 50, ein(k)) + 3 * math.sin(t * 9) * (1 - k), depth=90)
        man(c, 900, t, y=SND, s=1.4, facing=-1, gaze=-0.6)
    elif i == 1:                                 # and flew with its iron pole toward the people
        k = seg(u, 0.0, 0.8 * d)
        cam(c, 1.0, CX, 1150, t=t); shore(c, t); wind(c, t, 1.0, sp=1.6)
        x = lerp(420, 700, k); y = SND - 280 - 60 * math.sin(math.pi * k * 0.8)
        umbrella(c, x, y, ang=lerp(-70, -88, k), depth=90, L=480)
        man(c, 940, t, y=SND, s=1.4, facing=-1, fear=seg(k, 0.3, 0.8), gaze=-0.8, lean=-10 * seg(k, 0.5, 0.9))
        if k > 0.9: glow_blob(c, 900, SND - 260, 140, RED, 0.5)
    elif i == 2:                                 # the umbrella is a big sheet of cloth, the wind pushes it hard
        cam(c, 1.0, CX, 1150, t=t); shore(c, t); wind(c, t, 1.0, sp=1.4)
        umbrella(c, UX + 120, SND, ang=8 + 2 * math.sin(t * 8), depth=90)
        k = seg(u, 0.2 * d, 0.5 * d)
        for j in range(3):
            arrow(c, UX - 260 + 40 * j, SND - 600 + 60 * j, UX - 40 + 40 * j, SND - 580 + 60 * j, ORANGE, 12, k, head=32)
    elif i == 3:                                 # if the pole isn't buried well, it comes out all at once
        k = ein(seg(u, 0.4 * d, 0.8 * d))
        cam(c, 1.2, UX + 150, 1300, t=t); shore(c, t, cut=True); wind(c, t, 0.8, y0=700, y1=1000)
        umbrella(c, UX + 100 + 120 * k, SND - 110 * k, ang=lerp(5, 30, k), depth=70)
        stroke(c, line((UX + 220, SND), (UX + 220, SND + 70)), RED, 6, 1 - k, glow=0.8)
        for yy in (SND, SND + 70): stroke(c, line((UX + 202, yy), (UX + 238, yy)), RED, 6, 1 - k)
    elif i == 4:                                 # the end of the pole is sharp, so it goes in like a spear
        cam(c, 1.0, CX, 1150, t=t); dark(c)
        k = seg(u, 0.0, 0.8 * d)
        x = lerp(-150, 700, eout(k))
        stroke(c, line((x - 700, 1180), (x, 1180)), WHITE, 22, 1.0, glow=0.4)
        tp = skia.Path(); tp.moveTo(x, 1160); tp.lineTo(x + 110, 1180); tp.lineTo(x, 1200); tp.close(); fill(c, tp, (210, 220, 240), 1.0); stroke(c, tp, RED, 4, 1.0, glow=1.0)
        for j in range(5): stroke(c, line((x - 760 - 60 * j, 1140 + 20 * j), (x - 900 - 60 * j, 1140 + 20 * j)), WHITE, 3, 0.4, glow=0.3)
        glow_blob(c, x + 100, 1180, 120, RED, 0.4 * seg(k, 0.6, 1.0))
    elif i == 5:                                 # and the more the wind grows, the force grows many times
        cam(c, 1.0, CX, 1150, t=t); dark(c)
        k = smooth(seg(u, 0.4 * d, 0.8 * d))
        for row, (w_, f_) in enumerate(((1.0, 1.0), (2.0, 4.0 * k + (1 - k) * 1.0))):
            y = 900 + 460 * row
            for j in range(int(w_)): arrow(c, 120 + 90 * j, y - 30 + 60 * j, 260 + 90 * j, y - 30 + 60 * j, CYAN, 8, 1.0, head=22)
            umbrella(c, 520, y + 120, ang=80, depth=0, L=180, tip=False)
            arrow(c, 640, y, 640 + 85 * f_, y, ORANGE, 14 + 4 * row, 1.0, head=36)
        label(c, "×٤", 860, 1250, 72, ORANGE, seg(u, 0.75 * d, 0.9 * d))
    elif i == 6:                                 # one: bury the pole about 60 cm in the sand
        k = smooth(seg(u, 0.1 * d, 0.7 * d))
        cam(c, 1.0, CX, 1250, t=t); shore(c, t, cut=True)
        umbrella(c, UX + 100, SND - 220 * (1 - k) * 0, depth=lerp(60, 280, k))
        stroke(c, line((UX + 220, SND), (UX + 220, SND + 280 * k)), GREEN, 8, 1.0, glow=0.8)
        for yy in (SND, SND + 280 * k): stroke(c, line((UX + 200, yy), (UX + 240, yy)), GREEN, 7, 1.0)
        label(c, "٦٠ سنتي", UX + 380, SND + 160, 72, GREEN, seg(u, 0.5 * d, 0.7 * d))
        check(c, 860, 900, 45, seg(u, 0.75 * d, 0.92 * d))
    elif i == 7:                                 # two: tilt the umbrella into the wind
        k = smooth(seg(u, 0.1 * d, 0.6 * d))
        cam(c, 1.0, CX, 1150, t=t); shore(c, t); wind(c, t, 1.0)
        umbrella(c, UX + 200, SND, ang=lerp(0, -30, k), depth=200)
        check(c, 860, 900, 45, seg(u, 0.7 * d, 0.9 * d))
    elif i == 8:                                 # three: if the wind gets strong, close the umbrella at once
        k = smooth(seg(u, 0.2 * d, 0.7 * d))
        cam(c, 1.0, CX, 1150, t=t); shore(c, t); wind(c, t, 1.0, sp=1.6)
        umbrella(c, UX + 200, SND, ang=-5, open_k=1 - k, depth=200)
        man(c, UX + 420, t, y=SND, s=1.6, facing=-1, hands=(None, (UX + 250, SND - 400)))
        check(c, 860, 900, 45, seg(u, 0.75 * d, 0.92 * d))
    elif i == 9:                                 # an umbrella's shade is nice... but tie it well
        cam(c, 1.0, CX, 1150, t=t); shore(c, t)
        umbrella(c, CX, SND, depth=280)
        sh = skia.Path(); sh.addOval(skia.Rect.MakeLTRB(CX - 300, SND + 10, CX + 300, SND + 70)); fill(c, sh, (40, 30, 20), 0.6)
        k = seg(u, 0.3 * d, 0.7 * d)
        for s_ in (-1, 1):
            stroke(c, line((CX + 230 * s_, SND - 470), (CX + 420 * s_, SND)), GREEN, 5, k, glow=0.8)
            stroke(c, line((CX + 420 * s_, SND - 20), (CX + 420 * s_, SND + 40)), WHITE, 8, k)
    else:
        outro(c, u, d, i, t, teaser="بكره: خطر جديد")
    c.restore()

    if i == 0: C("الشمسية اتخلعت من الرملة", -1.0, px=90)
    elif i == 1: C("وطارت ناحية الناس", 0.0, color=RED, px=100)
    elif i == 2: C("والهوا بيزقها بقوة كبيرة", 0.0, color=YEL, px=88)
    elif i == 3: C("بتطلع مرة واحدة", 0.0, color=YEL, px=100)
    elif i == 4: C("بيدخل زي الرمح", 0.0, color=RED, px=104)
    elif i == 5: C("الهوا يزيد… القوة تزيد أضعاف", 0.0, color=ORANGE, px=82)
    elif i == 6: step(c, u, 1); C("ادفن العصاية في الرملة", 0.3, color=GREEN, px=90)
    elif i == 7: step(c, u, 2); C("ميل الشمسية ناحية الهوا", 0.3, color=GREEN, px=88)
    elif i == 8: step(c, u, 3); C("لو الهوا شد… اقفلها", 0.3, color=GREEN, px=92)
    elif i == 9: C("اربطها كويس", 0.0, color=GREEN, px=110)


def cfg():
    return cfg_default("water", sfx=[(when(0, 0.5), "whoosh", 0.08)])


if __name__ == "__main__":
    run(sys.argv, shot, SCRIPT, PRE, SECTION, tag="s100", cfg=cfg)
