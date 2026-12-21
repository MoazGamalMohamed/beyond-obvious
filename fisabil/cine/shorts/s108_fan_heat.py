# -*- coding: utf-8 -*-
"""Physics of Danger daily short J108: an electric fan in extreme heat. A fan does not cool the air, it only moves
it. When the air is cooler than skin (about 35 C) moving air carries heat away; when the air is hotter than the body,
moving air pushes more heat in, like blowing oven air. Above body temperature find a cool place or air
conditioning, wet the skin before using a fan (evaporation), drink water and rest in the shade (WHO heat-health
guidance; CDC extreme-heat advice).
    python fisabil/cine/shorts/s108_fan_heat.py sheet - OUT.png [a b] | render VO_DIR OUT.mp4
"""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from apr_kit import *                                      # noqa: F401,F403

SCRIPT = os.path.join(HERE, "films", "shorts", "S108_fan_heat.md")
PRE = "FS-P108"; SECTION = {3, 6, 10}
FX_, FY_ = 760, 1150                                       # fan head
MX = 330


def fan(c, x, y, t, a=1.0, s=1.0, color=WHITE):
    stroke(c, line((x, y + 90 * s), (x, FL)), color, 10, a, glow=0.3)
    stroke(c, line((x - 90 * s, FL), (x + 90 * s, FL)), color, 10, a, glow=0.3)
    stroke(c, circle(x, y, 130 * s), color, 6, a, glow=0.5)
    for j in range(3):
        an = t * 14 + j * 2 * math.pi / 3
        bl = skia.Path(); bl.addOval(skia.Rect.MakeLTRB(-25 * s, -110 * s, 25 * s, 0)); c.save(); c.translate(x, y); c.rotate(math.degrees(an)); fill(c, bl, color, 0.6 * a); c.restore()
    fill(c, circle(x, y, 18 * s), color, a)


def airflow(c, t, color, a=1.0, x0=620, x1=420, y=1150, n=6):
    for j in range(n):
        q = (t * 1.6 + j / n) % 1.0
        yy = y - 120 + 240 * (j / (n - 1))
        arrow(c, lerp(x0, x1, q), yy, lerp(x0, x1, q) - 70, yy, color, 6, a * math.sin(math.pi * q), head=18)


def therm(c, x, y, frac, color, a=1.0, txt=None, h=360):
    stroke(c, line((x, y), (x, y - h)), WHITE, 26, a, glow=0.3)
    stroke(c, line((x, y), (x, y - h * frac)), color, 14, a, glow=0.8); fill(c, circle(x, y + 20, 34), color, a)
    if txt: label(c, txt, x, y + 110, 60, color, a)


def sitter(c, t, red=0.0, sweat=0.0, **kw):
    hp_ = (MX, FL - 230)
    figure(c, hp_, PS, t, 1.0, facing=1, feet=((MX + 140, FL), (MX + 170, FL)), knee=(-1, -1), red=red, **kw)
    ch = (MX - 80, FL - 230); stroke(c, line((ch[0] - 40, FL - 220), (MX + 70, FL - 220)), ORANGE, 12, 1.0, glow=0.3)
    stroke(c, line((ch[0] - 40, FL - 220), (ch[0] - 60, FL - 640)), ORANGE, 12, 1.0, glow=0.3)
    stroke(c, line((ch[0] - 30, FL - 220), (ch[0] - 30, FL)), ORANGE, 8, 1.0, glow=0); stroke(c, line((MX + 60, FL - 220), (MX + 60, FL)), ORANGE, 8, 1.0, glow=0)
    if sweat > 0:
        hc_ = head_c(hp_, PS, 1)
        for j in range(3):
            q = (t * 0.8 + j / 3) % 1.0
            fill(c, circle(hc_[0] - 40 + 40 * j, hc_[1] + 40 + 80 * q, 9), CYAN, sweat * (1 - q))
    return hp_


def shot(c, i, u, d, t):
    C = lambda s, *a, **k: caption(c, u, d, s, *a, **k)
    c.save()
    if i == 0:                                   # the heat is over forty, and you're sitting in front of the fan
        cam(c, 1.0, CX, 1150, t=t); dark(c); floor(c, FL)
        sitter(c, t, sweat=1.0); fan(c, FX_, FY_, t); airflow(c, t, ORANGE, 0.8)
        therm(c, 900, 820, 0.85, RED, 1.0, "فوق ٤٠", h=220)
    elif i == 1:                                 # and instead of cooling down you feel you're heating up more
        cam(c, 1.0, CX, 1150, t=t); dark(c); floor(c, FL)
        k = seg(u, 0.0, d)
        hp_ = sitter(c, t, red=0.7 * k, sweat=1.0, fear=k * 0.5); fan(c, FX_, FY_, t); airflow(c, t, RED, 1.0)
        glow_blob(c, MX + 20, FL - 420, 220, RED, 0.35 * k)
    elif i == 2:                                 # the fan doesn't cool the air; it only moves it
        cam(c, 1.0, CX, 1150, t=t); dark(c); floor(c, FL)
        fan(c, CX, FY_, t)
        therm(c, 200, 1300, 0.8, RED, 1.0); therm(c, 880, 1300, 0.8, RED, seg(u, 0.3 * d, 0.5 * d))
        airflow(c, t, ORANGE, 1.0, x0=380, x1=200, y=FY_ - 200, n=3); airflow(c, t, ORANGE, 1.0, x0=900, x1=720, y=FY_ - 200, n=3)
    elif i == 3:                                 # when the air is cooler than your body, it takes the heat from you
        cam(c, 1.0, CX, 1150, t=t); dark(c); floor(c, FL)
        hp_ = sitter(c, t)
        fan(c, FX_, FY_, t, color=CYAN); airflow(c, t, CYAN, 1.0)
        for j in range(4):
            q = (t * 1.0 + j / 4) % 1.0
            p0 = point(hp_, PS, 1, 0, -20, -60 - 30 * j)
            arrow(c, p0[0], p0[1], p0[0] - 100 - 120 * q, p0[1] - 40 * q, ORANGE, 6, 0.8 * (1 - q), head=18)
        label(c, "الهوا", FX_, FY_ - 230, 60, CYAN, 1.0); label(c, "جسمك", MX, FL - 680, 60, WHITE, 1.0)
    elif i == 4:                                 # but when the air is hotter than your body, it throws heat onto you
        cam(c, 1.0, CX, 1150, t=t); dark(c); floor(c, FL)
        hp_ = sitter(c, t, red=0.5)
        fan(c, FX_, FY_, t, color=RED); airflow(c, t, RED, 1.0)
        for j in range(4):
            q = (t * 1.0 + j / 4) % 1.0
            p0 = point(hp_, PS, 1, 0, 40, -60 - 30 * j)
            arrow(c, p0[0] + 220 - 160 * q, p0[1] - 40 + 40 * q, p0[0] + 140 - 160 * q, p0[1] - 20 + 40 * q, ORANGE, 6, 0.8 * math.sin(math.pi * q), head=18)
        label(c, "الهوا", FX_, FY_ - 230, 60, RED, 1.0); label(c, "جسمك", MX, FL - 680, 60, WHITE, 1.0)
    elif i == 5:                                 # so the fan here is as if it's blowing oven air at you
        cam(c, 1.0, CX, 1150, t=t); dark(c); floor(c, FL)
        sitter(c, t, red=0.8, sweat=1.0)
        ov = skia.Path(); ov.addRoundRect(skia.Rect.MakeLTRB(620, FL - 520, 1000, FL), 20, 20); fill(c, ov, (40, 30, 30), 1.0); stroke(c, ov, ORANGE, 6, 1.0, glow=0.6)
        dr = skia.Path(); dr.addRoundRect(skia.Rect.MakeLTRB(650, FL - 420, 970, FL - 120), 14, 14); fill(c, dr, (120, 40, 20), 1.0)
        glow_blob(c, 810, FL - 270, 200, ORANGE, 0.5 + 0.2 * math.sin(t * 5))
        airflow(c, t, ORANGE, 1.0, x0=620, x1=420, y=FL - 300)
    elif i == 6:                                 # one: if the weather is hotter than your body, find a cool place or AC
        cam(c, 1.0, CX, 1150, t=t); dark(c); floor(c, FL)
        ac = skia.Path(); ac.addRoundRect(skia.Rect.MakeLTRB(560, 820, 1000, 960), 20, 20); fill(c, ac, (40, 50, 60), 1.0); stroke(c, ac, CYAN, 6, 1.0, glow=0.6)
        for j in range(5): stroke(c, line((600 + 80 * j, 940), (560 + 80 * j, 940 + 140 + 30 * math.sin(t * 3 + j))), CYAN, 4, 0.6, glow=0.6)
        sitter(c, t, gaze=0.6)
        check(c, 860, 1250, 45, seg(u, 0.6 * d, 0.8 * d))
    elif i == 7:                                 # two: wet your skin with water, then the fan
        cam(c, 1.0, CX, 1150, t=t); dark(c); floor(c, FL)
        hp_ = sitter(c, t)
        k = seg(u, 0.1 * d, 0.4 * d)
        for j in range(8):
            q = RND[j]; p0 = point(hp_, PS, 1, 0, -30 + 70 * q[0], -40 - 150 * q[1])
            fill(c, circle(p0[0], p0[1], 8), CYAN, k)
        fan(c, FX_, FY_, t, color=CYAN); airflow(c, t, CYAN, seg(u, 0.45 * d, 0.6 * d))
        puff(c, MX + 30, FL - 450, t, seg(u, 0.5 * d, 0.7 * d), n=6, spread=120, rise=200, dirx=-0.6, sz=0.7)
        check(c, 860, 820, 45, seg(u, 0.7 * d, 0.9 * d))
    elif i == 8:                                 # three: drink water, and rest in the shade
        cam(c, 1.0, CX, 1150, t=t); dark(c); sky(c, t, 0.5); floor(c, FL)
        tr = skia.Path(); tr.addOval(skia.Rect.MakeLTRB(60, 840, 800, 1060)); fill(c, tr, (30, 70, 40), 1.0); stroke(c, tr, GREEN, 6, 1.0, glow=0.5)
        stroke(c, line((660, 1040), (660, FL)), (120, 90, 60), 30, 1.0, glow=0)
        hp_ = sitter(c, t)
        gl = point(hp_, PS, 1, 0, 70, -160)
        g = skia.Path(); g.addRect(skia.Rect.MakeLTRB(gl[0] - 24, gl[1] - 70, gl[0] + 24, gl[1])); fill(c, g, (80, 160, 220), 0.6); stroke(c, g, CYAN, 4, 1.0, glow=0.5)
        figure(c, hp_, PS, t, 1.0, facing=1, parts="front", hands=(None, (gl[0] - 10, gl[1] - 30)))
        check(c, 900, 1150, 45, seg(u, 0.6 * d, 0.8 * d))
    elif i == 9:                                 # the fan isn't always your friend
        cam(c, lerp(1.0, 1.3, smooth(seg(u, 0.0, d))), CX, 1150, t=t); dark(c); floor(c, FL)
        fan(c, CX, FY_, t, color=RED, s=1.4)
        glow_blob(c, CX, FY_, 320, RED, 0.25 + 0.1 * math.sin(t * 3))
    else:
        outro(c, u, d, i, t, teaser="بكره: خطر جديد")
    c.restore()

    if i == 0: C("الحر فوق الأربعين", -1.0, px=100)
    elif i == 1: C("حاسس إنك بتسخن أكتر", 0.0, color=RED, px=96)
    elif i == 2: C("المروحة بس بتحرك الهوا", 0.0, color=YEL, px=92)
    elif i == 3: C("بياخد الحرارة منك", 0.0, color=CYAN, px=98)
    elif i == 4: C("بيرمي الحرارة عليك", 0.0, color=RED, px=98)
    elif i == 5: C("بتنفخ عليك هوا فرن", 0.0, color=RED, px=98)
    elif i == 6: step(c, u, 1); C("دور على مكان بارد أو تكييف", 0.3, color=GREEN, px=84)
    elif i == 7: step(c, u, 2); C("بل جلدك… وبعدين المروحة", 0.3, color=GREEN, px=86)
    elif i == 8: step(c, u, 3); C("اشرب مية… وريح في الضل", 0.3, color=GREEN, px=88)
    elif i == 9: C("المروحة مش دايما صاحبتك", 0.0, color=RED, px=88)


def cfg():
    return cfg_default("tense", sfx=[])


if __name__ == "__main__":
    run(sys.argv, shot, SCRIPT, PRE, SECTION, tag="s108", cfg=cfg)
