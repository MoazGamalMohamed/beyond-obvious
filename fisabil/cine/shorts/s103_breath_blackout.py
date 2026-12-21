# -*- coding: utf-8 -*-
"""Physics of Danger daily short J103: deep breaths before diving (shallow-water blackout). The urge to come up
and breathe is driven by carbon dioxide building up in the blood, not by low oxygen. Repeated deep breaths
(hyperventilation) wash CO2 out, so the alarm comes late; oxygen runs out first and the swimmer blacks out with
no warning. No repeated deep breaths before diving, no breath-holding contests, always someone watching from above
(CDC / American Red Cross, hypoxic blackout).
    python fisabil/cine/shorts/s103_breath_blackout.py sheet - OUT.png [a b] | render VO_DIR OUT.mp4
"""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from apr_kit import *                                      # noqa: F401,F403

SCRIPT = os.path.join(HERE, "films", "shorts", "S103_breath_blackout.md")
PRE = "FS-P103"; SECTION = {3, 6, 10}
WS, DK, PB = 1260, 240, 1950                               # water surface, deck edge, pool bottom
POOL = (20, 70, 110)


def pool(c, t, a=1.0):
    dark(c)
    p = skia.Path(); p.addRect(skia.Rect.MakeLTRB(DK, WS, 1400, PB)); fill(c, p, POOL, 0.8 * a)
    for j in range(6):
        y = WS + 60 + 130 * j; stroke(c, line((DK, y + 10 * math.sin(t + j)), (1400, y + 10 * math.sin(t * 1.3 + j))), CYAN, 2, 0.12 * a, glow=0)
    water(c, WS, t, a, amp=5, x0=DK, x1=1500, fa=0.0)
    dk = skia.Path(); dk.addRect(skia.Rect.MakeLTRB(-300, WS - 40, DK, 2300)); fill(c, dk, (50, 54, 66), a); stroke(c, line((-300, WS - 40), (DK, WS - 40)), WHITE, 6, a, glow=0.4)
    stroke(c, line((DK, WS - 40), (DK, PB)), WHITE, 5, 0.6 * a, glow=0.3); stroke(c, line((DK, PB), (1400, PB)), WHITE, 5, 0.6 * a, glow=0.3)


def swimmer(c, x, y, t, eyes=1.0, ang=85, a=1.0, kick=1.0):
    hp_ = (x, y)
    k = 30 * math.sin(t * 6) * kick
    figure(c, hp_, 1.6, t, a, facing=1, lean=ang, eyes=eyes,
           feet=((x - 150, y - 10 + k), (x - 150, y + 20 - k)), hands=(point(hp_, 1.6, 1, ang, 10, -250), point(hp_, 1.6, 1, ang, 20, -250)))


def gauges(c, o2, co2, a=1.0, alarm=0.7, show=(1, 1)):
    x1, x2, y, h = 290, 700, 1600, 760
    if show[0]:
        vbar(c, x1, y, 170, h, o2, CYAN, a, None)
        label(c, "الأكسجين", x1, y + 80, 62, CYAN, a)
        stroke(c, line((x1 - 130, y - 0.12 * h), (x1 + 130, y - 0.12 * h)), RED, 5, a, glow=0.6, dash=(14, 10))
    if show[1]:
        vbar(c, x2, y, 170, h, co2, ORANGE, a, None)
        label(c, "تاني أكسيد الكربون", x2, y + 80, 50, ORANGE, a, maxw=700)
        stroke(c, line((x2 - 130, y - alarm * h), (x2 + 130, y - alarm * h)), YEL, 6, a, glow=0.8, dash=(14, 10))
        label(c, "الإنذار", x2, y - alarm * h - 50, 54, YEL, a)


def shot(c, i, u, d, t):
    C = lambda s, *a, **k: caption(c, u, d, s, *a, **k)
    c.save()
    if i == 0:                                   # you took deep breaths again and again to stay under longer
        cam(c, 1.0, CX, 1100, t=t); pool(c, t)
        br = 0.5 + 0.5 * math.sin(t * 5)
        man(c, 130, t, y=WS - 40, facing=1, lean=-6 * br, gaze=0.5)
        glow_blob(c, 150, WS - 40 - 260, 90 + 50 * br, CYAN, 0.35)
        for j in range(3):
            q = (t * 1.6 + j / 3) % 1.0
            arrow(c, 380 - 100 * q, WS - 400, 300 - 100 * q, WS - 390, CYAN, 6, 0.7 * (1 - q), head=18)
    elif i == 1:                                 # and under the water you fainted, without feeling anything
        k = seg(u, 0.0, d)
        cam(c, 1.0, CX, 1380, t=t); pool(c, t)
        x = lerp(380, 720, smooth(seg(k, 0.0, 0.5))); y = lerp(1480, 1720, smooth(seg(k, 0.5, 1.0)))
        swimmer(c, x, y, t, eyes=1 - seg(k, 0.4, 0.6), ang=lerp(85, 110, seg(k, 0.5, 1.0)), kick=1 - seg(k, 0.4, 0.55))
        bubbles(c, x + 120, y - 120, t, n=5, rise=300, a=1 - seg(k, 0.4, 0.6))
    elif i == 2:                                 # what makes you come up to breathe is not lack of oxygen
        cam(c, 1.0, CX, 1150, t=t); dark(c)
        gauges(c, 0.7, 0.3, show=(1, 0))
        xmark(c, 290, 760, 55, seg(u, 0.4 * d, 0.6 * d), 1.0, w=12)
    elif i == 3:                                 # it's the build-up of another gas in your blood: carbon dioxide
        cam(c, 1.0, CX, 1150, t=t); dark(c)
        k = smooth(seg(u, 0.1 * d, 0.85 * d))
        gauges(c, lerp(0.95, 0.6, k), lerp(0.4, 0.75, k))
        if k > 0.95: glow_blob(c, 700, 1600 - 0.7 * 760, 160, YEL, 0.5)
    elif i == 4:                                 # repeated deep breaths lower that gas, so the alarm doesn't ring
        cam(c, 1.0, CX, 1150, t=t); dark(c)
        k = smooth(seg(u, 0.1 * d, 0.7 * d))
        gauges(c, 0.95, lerp(0.4, 0.12, k))
        for j in range(3):
            q = (t * 1.5 + j / 3) % 1.0
            arrow(c, 960, 900 + 200 * q, 960, 960 + 200 * q, ORANGE, 8, 0.7 * (1 - q) * k, head=20)
    elif i == 5:                                 # the oxygen runs out first... and you black out thinking you're fine
        cam(c, 1.0, CX, 1150, t=t); dark(c)
        k = smooth(seg(u, 0.05 * d, 0.75 * d))
        gauges(c, lerp(0.95, 0.08, k), lerp(0.12, 0.5, k))
        if k > 0.9:
            glow_blob(c, 290, 1600 - 0.1 * 760, 160, RED, 0.6)
            c.drawPaint(skia.Paint(Color=col((0, 0, 0), 0.5 * seg(u, 0.75 * d, 0.95 * d))))
    elif i == 6:                                 # one: don't take deep breaths one after another before diving
        cam(c, 1.0, CX, 1100, t=t); pool(c, t)
        man(c, 130, t, y=WS - 40, facing=1, gaze=0.5)
        glow_blob(c, 150, WS - 300, 90, CYAN, 0.2)
        check(c, 860, 1000, 45, seg(u, 0.5 * d, 0.7 * d))
    elif i == 7:                                 # two: no game of who stays under longest
        cam(c, 1.0, CX, 1380, t=t); pool(c, t)
        swimmer(c, 520, 1480, t, kick=0.2); swimmer(c, 560, 1720, t, kick=0.2)
        ring(c, 880, 1150 + 260, 90, (t * 0.2) % 1.0, "", YEL, 1.0)
        xmark(c, 880, 1410, 70, seg(u, 0.4 * d, 0.6 * d), 1.0, w=14)
    elif i == 8:                                 # three: always someone above with eyes on you
        cam(c, 1.0, CX, 1100, t=t); pool(c, t)
        swimmer(c, 620, 1600, t)
        man(c, 130, t, y=WS - 40, facing=1, gaze=0.6, head_tilt=20)
        eye = head_c(hip(130, WS - 40), PS, 1)
        stroke(c, line((eye[0] + 60, eye[1] + 10), (620, 1540)), GREEN, 5, seg(u, 0.1 * d, 0.3 * d), glow=0.8, dash=(18, 12))
        check(c, 860, 900, 45, seg(u, 0.6 * d, 0.8 * d))
    elif i == 9:                                 # blacking out with no warning... is the most dangerous
        cam(c, 1.0, CX, 1100, t=t); pool(c, t)
        k = seg(u, 0.0, d)
        swimmer(c, 680, lerp(1620, 1820, k), t, eyes=0.0, ang=115, kick=0.0)
        bell(c, 880, 1420, t, 1.0, 0.0)
        xmark(c, 880, 1420, 80, seg(u, 0.3 * d, 0.5 * d), 1.0, w=14)
    else:
        outro(c, u, d, i, t, teaser="بكره: خطر جديد")
    c.restore()

    if i == 0: C("نفس عميق كذا مرة ورا بعض", -1.0, px=88)
    elif i == 1: C("وتحت… غمي عليك", 0.0, color=RED, px=104)
    elif i == 2: C("مش قلة الأكسجين", 0.0, color=YEL, px=104)
    elif i == 3: C("تراكم غاز تاني في دمك", 0.0, color=ORANGE, px=92)
    elif i == 4: C("فالإنذار ما بيرنش", 0.0, color=RED, px=100)
    elif i == 5: C("والأكسجين بيخلص الأول", 0.0, color=RED, px=94)
    elif i == 6: step(c, u, 1); C("ما تاخدش نفس عميق ورا بعض", 0.3, color=GREEN, px=80)
    elif i == 7: step(c, u, 2); C("بلاش لعبة مين يقعد أطول", 0.3, color=GREEN, px=86)
    elif i == 8: step(c, u, 3); C("دايما حد فوق عينه عليك", 0.3, color=GREEN, px=88)
    elif i == 9: C("الغطس من غير إنذار… هو الأخطر", 0.0, color=RED, px=80)


def cfg():
    return cfg_default("water", sfx=[(when(1, 0.5), "drop", 0.08)])


if __name__ == "__main__":
    run(sys.argv, shot, SCRIPT, PRE, SECTION, tag="s103", cfg=cfg)
